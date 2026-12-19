// Cloudflare Pages Function: POST /api/order
//
// Free trial  -> creates a 24h M3U demo line on the reseller panel (template
//                "Canada - only") and emails the logins to the client via Resend.
//                You also get a copy at help@mojo4k.com.
// Paid plans  -> only emails the order to help@mojo4k.com so it can be done by hand.
//
// Secrets (Cloudflare Pages > Settings > Variables and secrets):
//   PANEL_API_KEY  reseller API key
//   RESEND_KEY     Resend API key (domain mojo4k.com verified)
// Optional variables:
//   PANEL_API_URL  default https://tvpluspanel.ru/api/api.php (falls back to activationpanel.ru)
//   PANEL_PACK     package/template id to skip the name lookup (Canada - only = 37912)
//   SERVER_URL     server/DNS sent to clients, e.g. http://line.example.com:8080
//   PANEL_TEMPLATE name of the template to look up, default "Canada - only"
//   ADMIN_EMAIL    default help@mojo4k.com
//   FROM_EMAIL     default "Mojo4K <help@mojo4k.com>"

const PANEL_URLS = ['https://tvpluspanel.ru/api/api.php', 'https://activationpanel.ru/api/api.php'];
const TRIAL_RE = /trial|essai|demo/i;
const ONE_DAY = 86400;

const json = (body, status = 200) =>
  new Response(JSON.stringify(body), {
    status,
    headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' },
  });

const esc = (s) =>
  String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

const clean = (v, max = 300) => String(v ?? '').trim().slice(0, max);

export async function onRequestPost({ request, env, waitUntil }) {
  let d;
  try {
    d = await request.json();
  } catch {
    return json({ success: false, message: 'Invalid request' }, 400);
  }
  if (d._honey) return json({ success: true }); // bot

  const o = {
    name: clean(d.name, 80),
    email: clean(d.email, 120).toLowerCase(),
    whatsapp: clean(d.whatsapp, 40),
    country: clean(d.country, 60),
    device: clean(d.device, 60),
    devices: clean(d.devices, 30),
    plan: clean(d.plan, 60) || 'Free 24h trial',
    notes: clean(d.notes, 1000),
    page: clean(d.page, 200),
  };
  if (!o.name || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(o.email)) {
    return json({ success: false, message: 'Please add your name and a valid email.' }, 400);
  }
  o.ip = request.headers.get('CF-Connecting-IP') || '';

  const admin = env.ADMIN_EMAIL || 'help@mojo4k.com';
  const from = env.FROM_EMAIL || 'Mojo4K <help@mojo4k.com>';

  // ---------- Paid plans: just tell the owner ----------
  if (!TRIAL_RE.test(o.plan)) {
    const ok = await sendEmail(env, {
      from,
      to: [admin],
      reply_to: o.email,
      subject: `New order: ${o.plan} (${o.devices || '1 Device'}) - ${o.name}`,
      html: adminHtml('New paid order', o),
    });
    if (!ok) return json({ success: false, message: 'Could not send your order. Please try again.' }, 502);
    return json({ success: true, type: 'order' });
  }

  // ---------- Free trial ----------
  // One trial per email and per IP (best effort, per Cloudflare data centre cache).
  const cache = caches.default;
  const keys = [`https://trial-lock.mojo4k.com/e/${encodeURIComponent(o.email)}`];
  if (o.ip) keys.push(`https://trial-lock.mojo4k.com/ip/${encodeURIComponent(o.ip)}`);
  for (const k of keys) {
    if (await cache.match(k)) {
      waitUntil(
        sendEmail(env, {
          from, to: [admin], reply_to: o.email,
          subject: `Repeat trial request (not sent): ${o.name}`,
          html: adminHtml('Repeat free trial request. No new line was created.', o),
        })
      );
      return json({
        success: false,
        code: 'duplicate',
        message: 'A free trial was already sent to this email or network. Check your inbox and spam folder, or contact us on WhatsApp.',
      }, 429);
    }
  }

  let line;
  try {
    line = await createTrial(env, o);
  } catch (err) {
    // Panel failed: hand it to the owner so the client still gets a trial.
    waitUntil(
      sendEmail(env, {
        from, to: [admin], reply_to: o.email,
        subject: `ACTION NEEDED: free trial failed for ${o.name}`,
        html: adminHtml(`Automatic trial failed: ${esc(err.message)}. Please create it manually.`, o),
      })
    );
    return json({ success: true, type: 'manual' });
  }

  const sent = await sendEmail(env, {
    from,
    to: [o.email],
    reply_to: admin,
    subject: 'Your Mojo4K free trial is ready',
    html: clientHtml(o, line),
  });

  const lock = new Response('1', { headers: { 'Cache-Control': `max-age=${30 * ONE_DAY}` } });
  waitUntil(Promise.all(keys.map((k) => cache.put(k, lock.clone()))));
  waitUntil(
    sendEmail(env, {
      from, to: [admin], reply_to: o.email,
      subject: `${sent ? 'Trial sent' : 'TRIAL EMAIL FAILED'}: ${o.name}`,
      html: adminHtml(
        sent ? 'Free trial created and emailed to the client.' : 'Trial line created but the email to the client FAILED. Please send it manually.',
        o,
        line
      ),
    })
  );

  return json({ success: true, type: sent ? 'trial' : 'manual' });
}

// ---------- Panel ----------
async function panel(env, params) {
  const urls = env.PANEL_API_URL ? [env.PANEL_API_URL] : PANEL_URLS;
  let lastErr;
  for (const base of urls) {
    try {
      const u = new URL(base);
      for (const [k, v] of Object.entries(params)) u.searchParams.set(k, v);
      u.searchParams.set('api_key', env.PANEL_API_KEY);
      const res = await fetch(u.toString(), { headers: { Accept: 'application/json' } });
      const text = await res.text();
      let data;
      try { data = JSON.parse(text); } catch { throw new Error(`panel returned non-JSON (${res.status})`); }
      return data;
    } catch (e) {
      lastErr = e;
    }
  }
  throw lastErr || new Error('panel unreachable');
}

const norm = (s) => String(s || '').toLowerCase().replace(/[^a-z0-9]/g, '');

async function findPack(env) {
  if (env.PANEL_PACK) return env.PANEL_PACK;
  const want = norm(env.PANEL_TEMPLATE || 'Canada - only');
  const list = await panel(env, { action: 'bouquet' });
  const arr = Array.isArray(list) ? list : Object.values(list || {});
  const hit = arr.find((b) => b && norm(b.name) === want);
  if (!hit) throw new Error(`template "${env.PANEL_TEMPLATE || 'Canada - only'}" not found in panel bouquet list`);
  return String(hit.id);
}

async function createTrial(env, o) {
  if (!env.PANEL_API_KEY) throw new Error('PANEL_API_KEY secret missing');
  const pack = await findPack(env);
  const data = await panel(env, {
    action: 'new',
    type: 'm3u',
    sub: '99', // demo (24h), uses 1 demo ticket
    pack,
    note: `Website trial - ${o.name} - ${o.email}${o.whatsapp ? ' - ' + o.whatsapp : ''}`.slice(0, 250),
  });
  const r = Array.isArray(data) ? data[0] : data;
  if (!r || String(r.status) !== 'true' || !r.url) {
    throw new Error(`panel said: ${(r && (r.message || r.messasge)) || JSON.stringify(data).slice(0, 200)}`);
  }
  // The panel can return the URL without a host ("http:///get.php?..."), so read the
  // logins with a regex and take the server from SERVER_URL when it is set.
  const username = (r.url.match(/[?&]username=([^&]+)/) || [])[1] || '';
  const password = (r.url.match(/[?&]password=([^&]+)/) || [])[1] || '';
  const fromPanel = (r.url.match(/^(https?:\/\/[^/?#]+)/i) || [])[1] || '';
  const host = (env.SERVER_URL || fromPanel || 'http://vpn.fanjerseys.space').replace(/\/+$/, '');
  if (!username || !password) throw new Error(`panel returned no logins: ${r.url}`);
  if (!host) throw new Error(`line ${username} created but no server URL (set SERVER_URL in Cloudflare)`);
  return {
    m3u: `${host}/get.php?username=${username}&password=${password}&type=m3u_plus&output=ts`,
    host,
    username,
    password,
    userId: r.user_id || '',
  };
}

// ---------- Email ----------
async function sendEmail(env, payload) {
  if (!env.RESEND_KEY) return false;
  try {
    const res = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: { Authorization: `Bearer ${env.RESEND_KEY}`, 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });
    return res.ok;
  } catch {
    return false;
  }
}

function rows(pairs) {
  return pairs
    .filter(([, v]) => v)
    .map(([k, v]) => `<tr><td style="padding:6px 12px;color:#666;white-space:nowrap">${esc(k)}</td><td style="padding:6px 12px;font-weight:600">${esc(v)}</td></tr>`)
    .join('');
}

function adminHtml(title, o, line) {
  return `<div style="font-family:Arial,sans-serif;font-size:14px;color:#111">
<h2 style="margin:0 0 12px">${title}</h2>
<table style="border-collapse:collapse;background:#f6f6f6;border-radius:8px">${rows([
    ['Name', o.name], ['Email', o.email], ['WhatsApp', o.whatsapp], ['Country', o.country],
    ['Device', o.device], ['Devices', o.devices], ['Plan', o.plan], ['Notes', o.notes],
    ['Page', o.page], ['IP', o.ip],
    ...(line ? [['Username', line.username], ['Password', line.password], ['Server', line.host], ['Panel user id', line.userId]] : []),
  ])}</table></div>`;
}

function clientHtml(o, l) {
  const first = o.name.split(' ')[0];
  return `<div style="font-family:Arial,sans-serif;font-size:15px;color:#111;max-width:560px;margin:0 auto">
<h2 style="margin:0 0 8px">Hi ${esc(first)}, your free trial is ready!</h2>
<p>Thanks for trying Mojo4K. Your 24-hour trial starts now. Use these details in any IPTV app (IPTV Smarters, TiviMate, IMPlayer, XCIPTV...) and choose <b>Xtream Codes</b> login:</p>
<table style="border-collapse:collapse;background:#f4f4f4;border-radius:10px;width:100%">${rows([
    ['Server URL', l.host], ['Username', l.username], ['Password', l.password],
  ])}</table>
<p style="margin-top:16px">Prefer an M3U playlist? Use this link:</p>
<p style="word-break:break-all;background:#f4f4f4;padding:10px;border-radius:8px;font-size:13px">${esc(l.m3u)}</p>
<p>Need help setting it up? Just reply to this email and we will walk you through it.</p>
<p>Enjoy,<br><b>The Mojo4K team</b><br><a href="https://mojo4k.com">mojo4k.com</a></p>
</div>`;
}
