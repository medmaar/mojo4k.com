# New device and app pages (gap-fill, Dec 2026)
DEV = "iptv-devices"
APP = "iptv-apps"
PAGES = [
dict(
 slug="iptv-chromecast", nav="Chromecast & Google TV", cluster="Device", parent=DEV, img="yellowstone", pos="center 35%",
 kw=["iptv chromecast", "chromecast iptv", "iptv google chromecast", "iptv sur chromecast", "gse iptv chromecast", "tivimate chromecast", "iptv smarters chromecast", "smarters player lite chromecast", "iptv google tv", "google tv streamer iptv"],
 about=["Chromecast", "Google TV", "Google Cast"],
 title="IPTV on Chromecast & Google TV: Setup and Best Apps",
 desc="Watch IPTV on Chromecast with Google TV and Google TV Streamer, or cast from your phone to older Chromecasts. Best apps, setup steps and casting tips.",
 h1="IPTV on Chromecast and Google TV",
 eyebrow="Chromecast IPTV",
 lede="\u201cChromecast\u201d now covers two very different devices: older cast-only dongles and Chromecast with Google TV, which runs full apps. The right IPTV setup depends on which one you have.",
 answer="On Chromecast with Google TV or the Google TV Streamer, install TiviMate, IMPlayer or IPTV Smarters from Google Play and log in with your Xtream Codes details, exactly like an Android TV box. On older Chromecasts without a remote, cast from a phone app that supports Google Cast, such as GSE Smart IPTV or IPTV Smarters. Installing an app on the device gives far better sports playback than casting.",
 card="Set up IPTV on Chromecast with Google TV, or cast to older Chromecasts.",
 body="""
<h2>Which Chromecast do you have?</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Device</th><th>Has a remote?</th><th>Runs apps?</th><th>Best IPTV method</th></tr></thead>
<tbody>
<tr><td>Google TV Streamer</td><td>Yes</td><td>Yes (Google TV)</td><td>Install TiviMate or IMPlayer</td></tr>
<tr><td>Chromecast with Google TV (4K / HD)</td><td>Yes</td><td>Yes (Google TV)</td><td>Install TiviMate or IMPlayer</td></tr>
<tr><td>Chromecast 3rd gen / Ultra / older</td><td>No</td><td>No</td><td>Cast from a phone app</td></tr>
<tr><td>TV with Chromecast built-in (Sony, TCL, Hisense Google TV)</td><td>Yes</td><td>Yes</td><td>Install an app on the TV</td></tr>
</tbody></table></div>

<h2>Setup on Chromecast with Google TV</h2>
<ol class="howto">
<li>From the home screen, open <strong>Search</strong> and find TiviMate, IMPlayer or IPTV Smarters in Google Play.</li>
<li>Install the app and open it.</li>
<li>Choose <strong>Add playlist \u2192 Xtream Codes</strong> and enter the server, username and password from your Mojo4K email.</li>
<li>Wait for channels and the TV guide to load, then set favourites.</li>
<li>For best stability, use the Ethernet adapter for Chromecast or 5 GHz Wi-Fi.</li>
</ol>
<p>The Chromecast with Google TV has limited storage. If it slows down, clear the app cache or uninstall unused apps. More tips in [[iptv-android-tv|IPTV on Android TV and Google TV]].</p>

<h2>Casting to an older Chromecast</h2>
<ol class="howto">
<li>Install a cast-capable IPTV app on your phone, such as GSE Smart IPTV (GSEIPTV) or IPTV Smarters.</li>
<li>Add your Mojo4K login in the phone app.</li>
<li>Make sure the phone and Chromecast are on the same Wi-Fi network.</li>
<li>Start a channel and tap the <strong>Cast</strong> icon, then pick your Chromecast.</li>
</ol>
<p>Some streams fail to cast because of their format. If a channel plays on the phone but not on the TV, try the HLS (m3u8) version of the stream, or move to a device that runs apps.</p>

<h2>Best IPTV apps for Google TV</h2>
<ul>
<li>[[tivimate|TiviMate]]: best TV guide and recording (Premium).</li>
<li>[[implayer|IMPlayer]]: modern design, syncs across devices.</li>
<li>[[iptv-smarters-pro|IPTV Smarters Pro]]: strong VOD browsing.</li>
<li>[[android-iptv-players|OTT Navigator and other Android players]] if you like to tinker.</li>
</ul>

<h2>Casting vs installing: why it matters for sports</h2>
<p>When you cast, your phone or the cast receiver handles the stream with less buffering headroom, and many cast receivers don't support catch-up or the EPG. A native app on Google TV gives faster channel changes and a full guide, which matters on game nights. See [[iptv-sports|IPTV for sports]].</p>
{{cta}}
""",
 faqs=[
  ("Can I watch IPTV on Chromecast?", "Yes. On Chromecast with Google TV, install an IPTV app like TiviMate. On older Chromecasts, cast from a phone app such as GSE Smart IPTV or IPTV Smarters."),
  ("Does TiviMate work on Chromecast?", "TiviMate works on Chromecast with Google TV and the Google TV Streamer because they run Android TV apps. It can't cast to older Chromecasts."),
  ("Why won't my IPTV channel cast to Chromecast?", "Some stream formats aren't supported by the cast receiver. Try the HLS (m3u8) output or install an app on a Google TV device."),
  ("Is Chromecast with Google TV good for 4K IPTV?", "The 4K model handles 4K streams well, especially with the Ethernet adapter. The HD model is limited to 1080p."),
 ],
 related=["iptv-android-tv", "tivimate", "implayer", "iptv-smarters-pro", "iptv-firestick", "iptv-devices", "iptv-web-player", "iptv-free-trial"],
),

dict(
 slug="iptv-hisense-tv", nav="Hisense TV (VIDAA)", cluster="Device", parent=DEV, img="family-feud", pos="center 30%",
 kw=["iptv hisense", "hisense iptv", "vidaa iptv", "iptv vidaa", "iptv smart tv", "iptv sur smart tv", "ip tv smart tv", "iptv sony", "smart iptv sony", "tcl iptv"],
 about=["Hisense", "VIDAA", "Smart TV"],
 title="IPTV on Hisense TV (VIDAA), Sony & TCL: Apps & Setup",
 desc="How to get IPTV on Hisense VIDAA, Sony and TCL smart TVs: which apps are available, MAC-based activation, when to add a Fire TV Stick, and setup steps.",
 h1="IPTV on Hisense, Sony and TCL smart TVs",
 eyebrow="Smart TV IPTV",
 lede="Samsung and LG get most of the attention, but many Canadian living rooms have a Hisense, Sony or TCL TV. The IPTV options depend on which operating system your TV runs.",
 answer="Check your TV's operating system first. Sony and many TCL and Hisense models run Google TV or Android TV, so you can install TiviMate or IPTV Smarters from Google Play. Hisense VIDAA TVs have a smaller app store with a few MAC-activated IPTV players. TCL and Hisense Roku TVs have very limited IPTV support. When in doubt, a Fire TV Stick 4K is the simplest fix.",
 card="IPTV on Hisense VIDAA, Sony and TCL TVs, by operating system.",
 body="""
<h2>Find your TV's operating system</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>TV</th><th>Common operating systems</th><th>IPTV options</th></tr></thead>
<tbody>
<tr><td>Hisense</td><td>VIDAA, Google TV, Roku TV</td><td>VIDAA: limited store; Google TV: full apps</td></tr>
<tr><td>Sony Bravia</td><td>Google TV / Android TV</td><td>TiviMate, IMPlayer, Smarters</td></tr>
<tr><td>TCL</td><td>Google TV, Roku TV</td><td>Google TV: full apps; Roku: see [[iptv-roku|Roku guide]]</td></tr>
<tr><td>Philips, Sharp, Toshiba</td><td>Google TV, Fire TV, Roku, others</td><td>Depends on OS</td></tr>
</tbody></table></div>
<p>Look in <strong>Settings \u2192 About</strong> or at the logo when the TV starts up.</p>

<h2>Hisense VIDAA: what works</h2>
<p>VIDAA has its own app store with a short list of IPTV players. These usually work the same way: the app shows a MAC address and device key, you upload your playlist on the developer's website, and the TV loads it. Activation may be paid after a trial. Availability changes by region and firmware, so check the VIDAA app store on your TV.</p>
<ol class="howto">
<li>Open the VIDAA app store and search for \u201cIPTV\u201d.</li>
<li>Install a player and note the MAC address and key on screen.</li>
<li>On your phone or computer, go to the player's official website and add your Mojo4K M3U link or Xtream Codes login for that MAC.</li>
<li>Restart the app on the TV to load channels.</li>
</ol>
<p>If your VIDAA TV doesn't list a suitable player, plug in a Fire TV Stick or Google TV device instead.</p>

<h2>Sony, TCL and Hisense Google TV models</h2>
<p>These run the same apps as an Android TV box. Install [[tivimate|TiviMate]], [[implayer|IMPlayer]] or [[iptv-smarters-pro|IPTV Smarters]] from Google Play and log in with Xtream Codes. Full walkthrough: [[iptv-android-tv|IPTV on Android TV and Google TV]].</p>

<h2>Built-in TV apps vs a streaming stick</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th></th><th>Built-in TV app</th><th>Fire TV Stick 4K / Google TV device</th></tr></thead>
<tbody>
<tr><td>Cost</td><td>Free or small activation</td><td>About $60 to $90 CAD</td></tr>
<tr><td>App choice</td><td>Limited on VIDAA and Roku</td><td>All major players</td></tr>
<tr><td>Speed</td><td>Older TVs can be slow</td><td>Fast, updated regularly</td></tr>
<tr><td>Best for</td><td>Occasional viewing</td><td>Sports and daily use</td></tr>
</tbody></table></div>
<p>See [[iptv-firestick|IPTV on Firestick]] and [[smart-tv-iptv-players|smart TV IPTV players compared]].</p>
""",
 faqs=[
  ("Can I get IPTV on a Hisense VIDAA TV?", "Yes, with an IPTV player from the VIDAA app store, usually activated by MAC address. If none suits you, add a Fire TV Stick or Google TV device."),
  ("What is the best IPTV app for Sony TVs?", "Sony TVs run Google TV or Android TV, so TiviMate, IMPlayer and IPTV Smarters from Google Play all work well."),
  ("Does IPTV work on TCL TVs?", "On TCL Google TV models, yes, with the same apps as Android TV. TCL Roku TVs have very limited IPTV support."),
  ("Do I need a box for IPTV on a smart TV?", "Not always, but a Fire TV Stick or Google TV device gives more app choice and better performance on older TVs."),
 ],
 related=["iptv-samsung-tv", "iptv-lg-tv", "iptv-android-tv", "iptv-firestick", "smart-tv-iptv-players", "iptv-roku", "iptv-devices", "iptv-free-trial"],
),

dict(
 slug="formuler-box", nav="Formuler boxes", cluster="Device", parent=DEV, img="nhl-composite", pos="center 30%",
 kw=["formuler box", "box formuler", "formuler iptv box", "formuler tv box", "iptv formuler", "formuler z8", "formuler z8 pro", "formuler z8 pro 4k", "formuler z10 pro max", "formuler z10 se", "formuler zx", "formuler z nano", "formuler z neo", "formuler z7", "formuler z+", "formuler z11 pro"],
 about=["Formuler", "MyTVOnline", "Android TV box"],
 title="Formuler Box Guide: Z11, Z10, Z8, ZX & Nano Compared",
 desc="Compare Formuler IPTV boxes for 2026: Z11 Pro Max, Z11 Pro, Z10 Pro Max, Z10 SE, Z8 Pro, ZX and Z Nano. Specs, MyTVOnline versions and which model to buy.",
 h1="Formuler IPTV boxes compared: Z11, Z10, Z8, ZX and Nano",
 eyebrow="Formuler box guide",
 lede="Formuler boxes are popular with IPTV users because they feel like a cable box: a proper remote, fast channel zapping and the MyTVOnline app built in. Here's how the range compares.",
 answer="For most people, the Formuler Z11 Pro Max is the best Formuler box in 2026, with 4 GB of RAM, 32 GB storage, Wi-Fi 6 and MyTVOnline 3. The Z11 Pro is a slightly cheaper alternative, and older Z10 and Z8 models still work well for HD and Full HD. All Formuler boxes work with Mojo4K using the MyTVOnline app or any Android IPTV player.",
 card="Every Formuler box compared, and which one suits you.",
 body="""
<h2>Formuler range at a glance</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Model</th><th>Generation</th><th>Highlights</th><th>Good for</th></tr></thead>
<tbody>
<tr><td>[[formuler-z11|Z11 Pro Max]]</td><td>Current</td><td>4 GB RAM, 32 GB, Wi-Fi 6, Bluetooth remote</td><td>4K, heavy users</td></tr>
<tr><td>Z11 Pro</td><td>Current</td><td>Similar platform, less RAM/storage</td><td>Best value 4K</td></tr>
<tr><td>Z11</td><td>Current</td><td>Entry model of the Z11 line</td><td>Budget 4K</td></tr>
<tr><td>Z10 Pro Max (4K)</td><td>Previous</td><td>4K, 4 GB RAM, dual-band Wi-Fi</td><td>Still capable</td></tr>
<tr><td>Z10 SE / Z10 Pro</td><td>Previous</td><td>Lower-cost 4K</td><td>HD/FHD viewing</td></tr>
<tr><td>Z8 / Z8 Pro</td><td>Older</td><td>4K-capable, less RAM</td><td>Second TV</td></tr>
<tr><td>ZX / ZX 5G</td><td>Older</td><td>Compact 4K box</td><td>Basic use</td></tr>
<tr><td>Z Nano / Z Neo / Z+ / Z7+</td><td>Legacy</td><td>Small, older chipsets</td><td>Replace if slow</td></tr>
</tbody></table></div>
<p>Specifications vary by revision; check Formuler's official listing for the exact unit you're buying.</p>

<h2>MyTVOnline versions</h2>
<p>Formuler's own IPTV app is MyTVOnline. Newer boxes run MyTVOnline 3, with a faster interface, better EPG and multi-portal support; older boxes run MyTVOnline 2. Both accept Xtream Codes logins (\u201cAdd Portal\u201d) and M3U playlists. Full guide: [[mytvonline|MyTVOnline setup]].</p>

<h2>Set up Mojo4K on any Formuler</h2>
<ol class="howto">
<li>Connect the box by Ethernet if possible and update the firmware (Settings \u2192 System update).</li>
<li>Open MyTVOnline 3 (or MyTVOnline 2 on older models).</li>
<li>Choose <strong>Add Portal</strong>, enter a name, then your Mojo4K server URL, username and password.</li>
<li>Let channels, VOD and EPG load, then organise favourites.</li>
<li>Prefer another app? Formuler runs Android, so [[tivimate|TiviMate]] and [[iptv-smarters-pro|IPTV Smarters]] also work.</li>
</ol>

<h2>Formuler vs other IPTV boxes</h2>
<p>Formuler's advantages are the remote, MyTVOnline and fast zapping. Its downsides are price and the lack of Google certification on many models, which limits some streaming apps like Netflix. If you also want official streaming apps, a certified Android TV box or a Fire TV Stick may suit you better. Compare in [[iptv-box|best IPTV box]] and [[iptv-box-brands|BuzzTV, Dreamlink, TVIP and Ugoos boxes]].</p>
{{plans}}
""",
 faqs=[
  ("Which Formuler box is best for IPTV?", "The Z11 Pro Max is the best all-rounder in 2026. The Z11 Pro is good value, and older Z10 models are still fine for HD and Full HD."),
  ("Is the Formuler Z8 still good?", "For a second TV and Full HD viewing, yes. For 4K and heavy use, a Z11 model is noticeably faster."),
  ("Does a Formuler box come with channels?", "No. Formuler boxes and MyTVOnline are empty until you add an IPTV subscription like Mojo4K."),
  ("Can I use TiviMate on a Formuler box?", "Yes. Formuler boxes run Android, so you can install TiviMate or IPTV Smarters alongside MyTVOnline."),
 ],
 related=["formuler-z11", "mytvonline", "iptv-box", "iptv-box-brands", "mag-box-iptv", "tivimate", "iptv-devices", "iptv-free-trial"],
),

dict(
 slug="iptv-box-brands", nav="BuzzTV, Dreamlink & TVIP", cluster="Device", parent=DEV, img="buffalo-bills", pos="60% 25%",
 kw=["buzztv xrs 4900", "buzztv xrs4500", "dreamlink t2", "dreamlink t3", "dreamlink box", "tvip s box", "tvip 605", "tvip s box 605", "tvip s box v 525", "ugoos am7", "homatics box q", "onn tv box", "mi box iptv", "xiaomi iptv box", "xiaomi iptv", "king365tv box", "nanomid", "tanggula x5", "global tv box", "dreamtv mini ultra hd", "iptv set top box", "set top box iptv", "iptv stb", "iptv receiver"],
 about=["Set-top box", "Android TV", "BuzzTV", "Dreamlink", "TVIP", "Ugoos"],
 title="BuzzTV, Dreamlink, TVIP & Ugoos IPTV Boxes Compared",
 desc="Compare popular IPTV set-top boxes in Canada: BuzzTV XRS 4900, Dreamlink T3, TVIP S-Box 605, Ugoos AM7, Homatics, Onn and Mi Box. Plus pre-loaded box warnings.",
 h1="IPTV set-top boxes compared: BuzzTV, Dreamlink, TVIP, Ugoos and more",
 eyebrow="IPTV box brands",
 lede="Beyond Formuler and MAG, a handful of box brands come up again and again in Canadian IPTV discussions. Here's what each one is good at, and which boxes to avoid.",
 answer="For a cable-box feel, BuzzTV, Dreamlink and TVIP boxes all work with standard IPTV logins. For the best all-round Android TV experience with official streaming apps, choose a Google-certified box such as the Ugoos AM7, Homatics Box R/Q, Onn 4K Pro or Nvidia Shield. Avoid boxes sold with a built-in \u201clifetime\u201d service, such as many King365, Nanomid or no-name boxes.",
 card="BuzzTV, Dreamlink, TVIP, Ugoos and other IPTV boxes compared.",
 body="""
<h2>Box brands compared</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Brand / model</th><th>Platform</th><th>Strengths</th><th>Watch out for</th></tr></thead>
<tbody>
<tr><td>BuzzTV XRS 4900 / XRS 4500</td><td>Android with BuzzTV launcher</td><td>Cable-style remote, built-in IPTV player, fast</td><td>Premium price</td></tr>
<tr><td>Dreamlink T2 / T3</td><td>Android</td><td>Popular in Canada, simple remote, portal support</td><td>Check firmware updates</td></tr>
<tr><td>TVIP S-Box v.605 / v.525</td><td>Linux and Android dual boot</td><td>Very fast zapping, M3U and portal support</td><td>Less app choice in Linux mode</td></tr>
<tr><td>Ugoos AM7</td><td>Android TV (certified)</td><td>Powerful, Dolby Vision, official apps</td><td>Higher price</td></tr>
<tr><td>Homatics Box R / Q</td><td>Android TV / Google TV (certified)</td><td>Official Netflix and apps, good value</td><td>Limited storage on some models</td></tr>
<tr><td>Onn 4K / 4K Pro (Walmart)</td><td>Google TV</td><td>Cheap, certified, easy</td><td>Basic hardware</td></tr>
<tr><td>Xiaomi Mi Box S / TV Box S</td><td>Google TV</td><td>Affordable, certified</td><td>Slower than Shield</td></tr>
<tr><td>[[iptv-android-tv|Nvidia Shield TV Pro]]</td><td>Android TV</td><td>Fastest, AI upscaling</td><td>Expensive</td></tr>
<tr><td>[[formuler-box|Formuler]] / [[mag-box-iptv|MAG]]</td><td>Android / Linux</td><td>Dedicated IPTV boxes</td><td>See their own guides</td></tr>
</tbody></table></div>

<h2>Pre-loaded IPTV boxes: why to be careful</h2>
<p>Some boxes are sold with a service already built in, often marketed with \u201cno monthly fees\u201d or \u201clifetime\u201d channels. Names that come up include King365 TV boxes, Nanomid, Tanggula, Global TV Box, EVDTV and similar. The problem: the box only works while that hidden service keeps running, and when it stops you usually can't add a normal subscription. Buy a standard box and choose your own service instead. More in [[buy-iptv|how to buy IPTV safely]].</p>

<h2>Enigma2 and satellite receivers</h2>
<p>Linux satellite receivers running Enigma2 (such as Dreambox and Vu+ models) can also play IPTV by importing an M3U playlist as a bouquet through a plugin. It works, but setup is technical and the interface is dated. If you're moving from satellite to IPTV, an Android TV box or Formuler is far easier day to day. Satellite-style boxes sold as “sat IPTV” receivers with a built-in service carry the same risks as other pre-loaded boxes.</p>

<h2>Which box should you buy?</h2>
<ul>
<li><strong>Cheapest good option:</strong> Fire TV Stick 4K Max or Onn 4K. See [[iptv-firestick|Firestick]].</li>
<li><strong>Best cable-box experience:</strong> BuzzTV, Dreamlink, TVIP or Formuler.</li>
<li><strong>Best all-rounder with Netflix, Crave and Disney+:</strong> a certified Android TV box (Ugoos, Homatics, Shield).</li>
<li><strong>Already have a MAG portal setup:</strong> MAG 524 or TVIP.</li>
</ul>

<h2>Setting up Mojo4K on these boxes</h2>
<ol class="howto">
<li>Update the box firmware and connect by Ethernet if possible.</li>
<li>Open the built-in IPTV app (BuzzTV, Dreamlink or TVIP) or install TiviMate on Android boxes.</li>
<li>Choose Xtream Codes, M3U or portal login, depending on the app.</li>
<li>Enter your Mojo4K details and wait for channels and EPG to load.</li>
<li>For portal (MAC) logins, send us the box's MAC address so we can activate it.</li>
</ol>
{{cta}}
""",
 faqs=[
  ("Is BuzzTV good for IPTV?", "BuzzTV boxes are popular for their cable-style remote and built-in player. They work with standard IPTV logins like Mojo4K."),
  ("Is the Dreamlink T3 still worth buying?", "It works well with Xtream Codes and portal logins. Make sure you're buying a genuine unit with current firmware."),
  ("What is the best Android box for IPTV?", "Nvidia Shield TV Pro for performance, Ugoos AM7 for high-end features, and Onn 4K or Homatics for value. All run TiviMate."),
  ("Should I buy an IPTV box with channels included?", "We advise against it. When the built-in service stops, the box often becomes useless. Buy a standard box and add your own subscription."),
 ],
 related=["iptv-box", "formuler-box", "mag-box-iptv", "iptv-android-tv", "iptv-firestick", "buy-iptv", "iptv-devices", "iptv-free-trial"],
),

dict(
 slug="smarters-player-lite", nav="Smarters Player Lite", cluster="App", parent=APP, img="hockey-canada", pos="center 30%",
 kw=["smarters players lite", "smarters player lite", "smart player lite", "iptv smarters lite", "smarters lite", "smarters pro lite", "smarters player lite firestick", "smarters player lite samsung tv", "smarters player lite sur tv samsung", "smarters player lite tv", "smarters player lite chromecast", "iptv smasters player lite", "smasters player lite t\u00e9l\u00e9charger"],
 about=["Smarters Player Lite", "IPTV Smarters"],
 title="Smarters Player Lite: Setup on iPhone, Apple TV & More",
 desc="Smarters Player Lite explained: how it differs from IPTV Smarters Pro, setup on iPhone, iPad, Apple TV and Android, Samsung TV options and common fixes.",
 h1="Smarters Player Lite: setup and how it differs from Smarters Pro",
 eyebrow="Smarters Player Lite",
 lede="Smarters Player Lite is the version of IPTV Smarters many iPhone and Apple TV users end up with. Here's what it does, how it differs from Smarters Pro, and how to connect Mojo4K.",
 answer="Smarters Player Lite is a free IPTV player from the makers of IPTV Smarters, available on iPhone, iPad, Apple TV and some other platforms. Like Smarters Pro, it doesn't include channels. Open it, choose Login with Xtream Codes API, enter your Mojo4K server, username and password, and live TV, movies and series load automatically.",
 card="Set up Smarters Player Lite and understand how it differs from Smarters Pro.",
 body="""
<h2>Smarters Player Lite vs IPTV Smarters Pro</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th></th><th>Smarters Player Lite</th><th>IPTV Smarters Pro</th></tr></thead>
<tbody>
<tr><td>Main platforms</td><td>iPhone, iPad, Apple TV</td><td>Android, Fire TV, Windows, Mac, iOS</td></tr>
<tr><td>Login</td><td>Xtream Codes, M3U</td><td>Xtream Codes, M3U</td></tr>
<tr><td>Live TV, VOD, series</td><td>Yes</td><td>Yes</td></tr>
<tr><td>EPG</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Price</td><td>Free (optional in-app features)</td><td>Free</td></tr>
</tbody></table></div>
<p>Names and features change between app versions. On Apple devices, the App Store listing is the version to use. Full Pro guide: [[iptv-smarters-pro|IPTV Smarters Pro]].</p>

<h2>Set up Smarters Player Lite</h2>
<ol class="howto">
<li>Install <strong>Smarters Player Lite</strong> from the App Store on your iPhone, iPad or Apple TV.</li>
<li>Open it and accept the terms.</li>
<li>Choose <strong>Login with Xtream Codes API</strong>.</li>
<li>Enter any name, then your Mojo4K username, password and server URL (include http:// and the port).</li>
<li>Tap <strong>Add user</strong>. Live TV, Movies, Series and the TV guide load in a minute or two.</li>
</ol>

<h2>Smarters Player Lite on Samsung, Firestick and Chromecast</h2>
<ul>
<li><strong>Samsung and LG TVs:</strong> availability in TV app stores varies by year and region. If you can't find it, use IBO Player Pro or another [[smart-tv-iptv-players|smart TV IPTV player]].</li>
<li><strong>Firestick and Android TV:</strong> use IPTV Smarters Pro or TiviMate instead; see [[downloader-app-iptv|installing with Downloader]].</li>
<li><strong>Chromecast:</strong> the iOS app can cast via AirPlay to Apple TV; for Chromecast, see [[iptv-chromecast|IPTV on Chromecast]].</li>
</ul>

<h2>Common Smarters Player Lite problems</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Problem</th><th>Fix</th></tr></thead>
<tbody>
<tr><td>\u201cInvalid login\u201d</td><td>Check for spaces, and that the URL includes http:// and the port</td></tr>
<tr><td>No TV guide</td><td>Settings \u2192 refresh EPG, then wait a few minutes</td></tr>
<tr><td>Movies section empty</td><td>Use Xtream Codes rather than an M3U link</td></tr>
<tr><td>Buffering</td><td>Switch to 5 GHz Wi-Fi; see [[iptv-buffering-fix|buffering fixes]]</td></tr>
<tr><td>App missing from store</td><td>Use [[iplaytv-iptvx|iPlayTV, IPTVX]] or [[implayer|IMPlayer]] instead</td></tr>
</tbody></table></div>
{{cta}}
""",
 faqs=[
  ("What is Smarters Player Lite?", "A free IPTV player from the IPTV Smarters developers, mainly for iPhone, iPad and Apple TV. You add your own subscription."),
  ("Is Smarters Player Lite the same as IPTV Smarters Pro?", "They share the same login method and most features. Lite is the version commonly found on Apple devices; Pro is common on Android, Fire TV and computers."),
  ("Is Smarters Player Lite free?", "Yes, the app is free to download. It doesn't include channels."),
  ("Can I get Smarters Player Lite on a Samsung TV?", "It depends on your TV model and region. If it isn't in the store, IBO Player Pro or Smart IPTV are good alternatives."),
 ],
 related=["iptv-smarters-pro", "iptv-apple-tv", "iplaytv-iptvx", "implayer", "smart-tv-iptv-players", "iptv-apps", "xtream-codes-iptv", "iptv-free-trial"],
),

dict(
 slug="mytvonline", nav="MyTVOnline", cluster="App", parent=APP, img="nhl-composite", pos="center 30%",
 kw=["mytvonline", "mytvonline 3", "mytvonline 2", "my tv online", "mytvonline setup", "mytvonline add portal", "mytvonline xtream"],
 about=["MyTVOnline", "Formuler"],
 title="MyTVOnline 3 Setup: Add Your IPTV Portal on Formuler",
 desc="MyTVOnline 3 guide for Formuler boxes: add an Xtream Codes portal or M3U playlist, set up the EPG, favourites, catch-up and recording, plus common fixes.",
 h1="MyTVOnline 3: add your IPTV portal on a Formuler box",
 eyebrow="MyTVOnline",
 lede="MyTVOnline is the built-in IPTV app on Formuler boxes and the main reason many people choose them. Here's how to connect Mojo4K and get the most from it.",
 answer="MyTVOnline is Formuler's own IPTV app, preinstalled on Formuler boxes (MyTVOnline 3 on current models, MyTVOnline 2 on older ones). To add Mojo4K, open MyTVOnline, choose Add Portal, select Xtream Codes (or enter a portal or M3U URL), type your server, username and password, and save. Channels, VOD and the EPG load automatically.",
 card="Add your IPTV portal in MyTVOnline 3 and fix common issues.",
 body="""
<h2>What MyTVOnline is</h2>
<p>MyTVOnline is a full IPTV player built by Formuler for its boxes. It feels like a cable box interface: a channel list, a full-screen EPG grid, catch-up, recording to USB and a dedicated remote. It doesn't include channels; it needs a subscription such as Mojo4K. It's only available on Formuler devices. See [[formuler-box|Formuler boxes compared]].</p>

<h2>Add Mojo4K in MyTVOnline 3</h2>
<ol class="howto">
<li>Open <strong>MyTVOnline 3</strong> from the Formuler home screen.</li>
<li>Select <strong>Add Portal</strong> (or Settings \u2192 Portals \u2192 Add).</li>
<li>Choose <strong>Xtream Codes</strong> as the login type.</li>
<li>Enter a portal nickname (e.g. Mojo4K), the server URL with port, your username and password.</li>
<li>Save and connect. Wait while channels, VOD and the guide download.</li>
<li>Use the remote's colour buttons to add favourites and open the EPG.</li>
</ol>
<p>On MyTVOnline 2 the steps are the same, with \u201cAdd Portal\u201d under Portals.</p>

<h2>Best MyTVOnline settings</h2>
<ul>
<li><strong>EPG:</strong> set the guide to update automatically and choose your local time zone.</li>
<li><strong>Player:</strong> try the alternative video decoder if a channel stutters.</li>
<li><strong>Recording:</strong> connect a USB drive formatted for the box, then record from the EPG.</li>
<li><strong>Parental control:</strong> lock adult groups under Settings.</li>
<li><strong>Channel groups:</strong> hide groups you never watch to speed up browsing.</li>
</ul>

<h2>MyTVOnline troubleshooting</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Problem</th><th>Fix</th></tr></thead>
<tbody>
<tr><td>Portal won't connect</td><td>Check the server URL includes http:// and port; check username and password for typos</td></tr>
<tr><td>EPG empty</td><td>Refresh the guide in portal settings and wait a few minutes</td></tr>
<tr><td>Channels freeze</td><td>Use Ethernet, switch decoder, see [[iptv-buffering-fix|buffering fixes]]</td></tr>
<tr><td>Box slow</td><td>Clear MyTVOnline cache, restart, update firmware</td></tr>
<tr><td>\u201cMax connections\u201d</td><td>Another device is using your login; see [[iptv-checker|checking your login]]</td></tr>
</tbody></table></div>

<h2>MyTVOnline vs TiviMate</h2>
<p>MyTVOnline is the smoother choice on Formuler hardware with its dedicated remote buttons. [[tivimate|TiviMate]] works on any Android TV device, including Formuler, and many users prefer its guide layout. Try both; your Mojo4K login works in each.</p>
{{cta}}
""",
 faqs=[
  ("What is MyTVOnline?", "MyTVOnline is Formuler's built-in IPTV player app. It needs an IPTV subscription such as Mojo4K to show channels."),
  ("Can I get MyTVOnline on Firestick or Android TV?", "No. MyTVOnline is exclusive to Formuler boxes. On other devices, use TiviMate or IPTV Smarters."),
  ("How do I add an M3U playlist in MyTVOnline?", "Choose Add Portal and select the M3U option, then paste your full M3U link. Xtream Codes is usually faster and loads VOD better."),
  ("Does MyTVOnline support recording?", "Yes, on supported channels, to a USB drive or storage connected to the Formuler box."),
 ],
 related=["formuler-box", "formuler-z11", "tivimate", "iptv-box", "xtream-codes-iptv", "iptv-apps", "iptv-buffering-fix", "iptv-free-trial"],
),

dict(
 slug="iplaytv-iptvx", nav="iPlayTV & IPTVX", cluster="App", parent=APP, img="yellowstone", pos="center 35%",
 kw=["iplaytv", "iplaytv apple tv", "iplaytv android", "iptvx", "iptvx apple tv", "iptvx android", "iplay iptv", "best iptv app apple tv", "iptv sur apple tv", "iptv on apple tv 4k", "iptv apple tv 4k"],
 about=["iPlayTV", "IPTVX", "Apple TV"],
 title="iPlayTV vs IPTVX: Best IPTV Apps for Apple TV (2026)",
 desc="iPlayTV and IPTVX compared for Apple TV, iPhone, iPad and Mac: features, EPG, pricing model, setup with Xtream Codes, and which one to choose.",
 h1="iPlayTV vs IPTVX: the best IPTV apps for Apple TV",
 eyebrow="Apple TV IPTV apps",
 lede="TiviMate doesn't exist on Apple devices, so Apple TV owners usually choose between iPlayTV and IPTVX. Both are excellent; they just suit different people.",
 answer="iPlayTV and IPTVX are paid IPTV players for Apple TV and other Apple devices. iPlayTV has a clean, TiviMate-like guide and focuses on live TV. IPTVX adds a polished movie and series library, multi-view and cross-device sync. Both accept Xtream Codes and M3U logins. Pick iPlayTV for live TV and sports, IPTVX for heavy VOD users.",
 card="Choose between iPlayTV and IPTVX on Apple TV, iPhone and Mac.",
 body="""
<h2>Side-by-side comparison</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th></th><th>iPlayTV</th><th>IPTVX</th></tr></thead>
<tbody>
<tr><td>Platforms</td><td>Apple TV, iPhone, iPad, Mac</td><td>Apple TV, iPhone, iPad, Mac</td></tr>
<tr><td>Login types</td><td>Xtream Codes, M3U</td><td>Xtream Codes, M3U</td></tr>
<tr><td>Strength</td><td>Fast live TV and EPG grid</td><td>Beautiful VOD library, multi-view</td></tr>
<tr><td>Catch-up</td><td>Yes (provider dependent)</td><td>Yes (provider dependent)</td></tr>
<tr><td>Pricing model</td><td>Paid in the App Store</td><td>Free download with paid unlock</td></tr>
<tr><td>Best for</td><td>Sports and channel surfing</td><td>Movies, series and families</td></tr>
</tbody></table></div>
<p>Pricing and features change; check the current App Store listing before buying.</p>

<h2>Set up iPlayTV or IPTVX with Mojo4K</h2>
<ol class="howto">
<li>Install iPlayTV or IPTVX from the App Store on your Apple TV.</li>
<li>Open the app and choose to add a playlist or provider.</li>
<li>Select <strong>Xtream Codes</strong> and enter your Mojo4K server URL, username and password.</li>
<li>Wait for channels, the guide and (in IPTVX) the movie library to load.</li>
<li>Set favourites, and on iPhone use the same login to sync where supported.</li>
</ol>

<h2>Other Apple TV options</h2>
<ul>
<li>[[implayer|IMPlayer]]: free with premium features, also on Android TV.</li>
<li>[[smarters-player-lite|Smarters Player Lite]]: free, simple.</li>
<li>GSE Smart IPTV: long-standing, supports casting.</li>
</ul>
<p>Full Apple setup guide: [[iptv-apple-tv|IPTV on Apple TV, iPhone and iPad]].</p>

<h2>Getting 4K on Apple TV</h2>
<p>Use an Apple TV 4K connected by Ethernet, set <strong>Settings \u2192 Video and Audio \u2192 Format</strong> to 4K SDR with \u201cMatch Dynamic Range\u201d on, and choose 4K channels in the app. See [[4k-iptv|4K IPTV]] for bandwidth needs.</p>
{{cta}}
""",
 faqs=[
  ("What is the best IPTV app for Apple TV?", "iPlayTV for live TV and sports, IPTVX for movies and series. IMPlayer is a good free alternative."),
  ("Does TiviMate work on Apple TV?", "No. TiviMate is Android-only. iPlayTV is the closest equivalent on Apple TV."),
  ("Are iPlayTV and IPTVX free?", "iPlayTV is a paid app. IPTVX is free to download with a paid unlock. Neither includes channels."),
  ("Can I use one Mojo4K login on Apple TV and iPhone?", "Yes, as long as your plan covers the number of devices streaming at the same time."),
 ],
 related=["iptv-apple-tv", "implayer", "smarters-player-lite", "iptv-apps", "4k-iptv", "tivimate", "xtream-codes-iptv", "iptv-free-trial"],
),

dict(
 slug="smart-tv-iptv-players", nav="Smart TV IPTV players", cluster="App", parent=APP, img="family-feud", pos="center 30%",
 kw=["set iptv", "set ip tv", "smartone iptv", "smartone iptv com", "smartone iptv generate", "smart stb tv", "duplecast", "duplecast iptv", "ibo player", "ibo player pro", "ib iptv", "iptv smart purple player", "purple iptv", "smart iptv player", "smart iptv pro", "smart pro iptv", "smart plus iptv", "net iptv", "hot iptv", "hotiptv"],
 about=["Smart TV", "IBO Player Pro", "SET IPTV", "SmartOne IPTV", "Duplecast"],
 title="Smart TV IPTV Players: IBO, SET IPTV, SmartOne & More",
 desc="Compare smart TV IPTV players for Samsung and LG: IBO Player Pro, SET IPTV, SmartOne, Duplecast, Smart STB, Purple Player and Hot IPTV. MAC activation explained.",
 h1="Smart TV IPTV players compared: IBO Player Pro, SET IPTV, SmartOne and more",
 eyebrow="Smart TV IPTV apps",
 lede="Samsung and LG TVs can't run TiviMate, so a family of smart TV players has grown up instead. Most use the same idea: a MAC address, a website upload and a small activation fee.",
 answer="IBO Player Pro is our top pick for Samsung and LG TVs, and it's included free for a year with Mojo4K's yearly plan. SET IPTV, SmartOne IPTV, Duplecast, Smart STB, Purple Player and Hot IPTV are solid alternatives. Most show a MAC address on screen; you add your M3U or Xtream Codes login on the developer's website and pay a small activation after the trial.",
 card="IBO Player Pro, SET IPTV, SmartOne, Duplecast and other smart TV players compared.",
 body="""
<h2>How MAC-activated smart TV players work</h2>
<ol class="howto">
<li>Install the player from the Samsung (Tizen) or LG (webOS) app store.</li>
<li>Open it and note the <strong>MAC address</strong> (and device key, if shown).</li>
<li>On a phone or computer, open the player's official website and find the playlist upload page.</li>
<li>Enter the MAC, then your Mojo4K M3U link or Xtream Codes details, and save.</li>
<li>Restart the app on your TV; channels load. Activate after the trial period if required.</li>
</ol>
<p>Only use the official website for each player. Lookalike sites exist that collect logins. Names like “Smart4IPTV”, “Smart Pro IPTV” or “Smart Plus IPTV” are used by several unrelated apps, so check the developer before you pay any activation fee.</p>

<h2>Players compared</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Player</th><th>Platforms</th><th>Login</th><th>Cost model</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>IBO Player Pro</td><td>Samsung, LG, Android, Fire TV, more</td><td>Xtream, M3U</td><td>Free 1 year with Mojo4K yearly plan</td><td>Netflix-style VOD rows, good EPG</td></tr>
<tr><td>SET IPTV</td><td>Samsung, LG, Android</td><td>M3U</td><td>Trial, then one-time activation</td><td>Simple, lightweight</td></tr>
<tr><td>SmartOne IPTV</td><td>Samsung, LG, Android</td><td>M3U, Xtream</td><td>Trial, then activation</td><td>\u201cGenerate\u201d refers to activating your MAC on its site</td></tr>
<tr><td>Duplecast</td><td>Samsung, LG, Android, Apple</td><td>Xtream, M3U</td><td>Trial, then activation</td><td>Modern interface</td></tr>
<tr><td>Smart STB</td><td>Samsung, LG</td><td>MAG portal</td><td>Subscription</td><td>Emulates a MAG box; needs portal</td></tr>
<tr><td>Purple Player (Smart TV)</td><td>Samsung, LG, Android</td><td>Xtream, M3U</td><td>Free / activation</td><td>Colourful, easy</td></tr>
<tr><td>Hot IPTV</td><td>Samsung, LG, others</td><td>Xtream, M3U</td><td>Trial, then activation</td><td>Fast loading</td></tr>
<tr><td>[[smart-iptv|Smart IPTV (SIPTV)]]</td><td>Samsung, LG</td><td>M3U</td><td>One-time activation</td><td>The original MAC upload player</td></tr>
<tr><td>[[flix-iptv|Flix IPTV]]</td><td>Samsung, LG, Android</td><td>Xtream, M3U</td><td>Trial, then activation</td><td>Customisable</td></tr>
</tbody></table></div>
<p>Availability in TV stores varies by model year and region, and prices change; check the official site of each app.</p>

<h2>Which one should you choose?</h2>
<ul>
<li><strong>Yearly Mojo4K customer:</strong> IBO Player Pro, since it's included.</li>
<li><strong>Want the simplest app:</strong> SET IPTV or Smart IPTV.</li>
<li><strong>Want VOD browsing and a nicer design:</strong> IBO Player Pro, Duplecast or Flix IPTV.</li>
<li><strong>Have a MAG portal:</strong> Smart STB.</li>
<li><strong>Older or slow TV:</strong> use a [[iptv-firestick|Fire TV Stick]] with TiviMate instead.</li>
</ul>
<p>Device guides: [[iptv-samsung-tv|Samsung TV]], [[iptv-lg-tv|LG TV]], [[iptv-hisense-tv|Hisense, Sony and TCL]].</p>
{{plans}}
""",
 faqs=[
  ("What is the best IPTV player for Samsung TV?", "IBO Player Pro is our top pick, followed by SET IPTV, Duplecast and Smart IPTV. Mojo4K's yearly plan includes IBO Player Pro free for a year."),
  ("What does SmartOne IPTV generate mean?", "It refers to activating your TV's MAC address and adding your playlist on the SmartOne IPTV website so the TV app can load it."),
  ("Do smart TV IPTV players include channels?", "No. They're players only. You add a subscription such as Mojo4K."),
  ("Why does my smart TV IPTV app ask for payment?", "Most smart TV players have a free trial and then charge a one-time or yearly activation fee to the app developer. This is separate from your IPTV subscription."),
 ],
 related=["iptv-samsung-tv", "iptv-lg-tv", "smart-iptv", "flix-iptv", "iptv-hisense-tv", "iptv-apps", "iptv-subscription", "iptv-free-trial"],
),

dict(
 slug="android-iptv-players", nav="Android IPTV players", cluster="App", parent=APP, img="buffalo-bills", pos="60% 25%",
 kw=["android iptv player", "iptv android", "best iptv app", "best iptv apps", "iptv player", "iptvapp", "iptv stream player", "ip tv stream player", "iptv stream player pro", "ott navigator premium", "lxtream", "lxtream player", "lxtream android tv", "perfect player", "perfect iptv", "lazy iptv", "lazyiptv deluxe", "myiptv player", "gecko iptv player", "flex iptv player", "wise iptv player", "soplayer iptv", "stremio iptv", "televizo", "iptv media player", "meilleur lecteur iptv android"],
 about=["Android", "IPTV player", "OTT Navigator", "Lxtream", "Perfect Player"],
 title="Best Android IPTV Players Beyond TiviMate (2026)",
 desc="The best Android IPTV player apps beyond TiviMate and Smarters: OTT Navigator, Lxtream, Perfect Player, IPTV Stream Player, Televizo, Lazy IPTV and Stremio.",
 h1="The best Android IPTV players beyond TiviMate",
 eyebrow="Android IPTV players",
 lede="TiviMate and IPTV Smarters get most of the attention, but Android has a deep bench of IPTV players. Some are faster on cheap boxes, some are better on phones, and some are free.",
 answer="Beyond TiviMate and IPTV Smarters, the best Android IPTV players are OTT Navigator (most powerful, with a premium tier), Lxtream (fast and simple for Xtream logins), Perfect Player (lightweight), Televizo (clean design) and IPTV Stream Player (good on phones). All work with Mojo4K's Xtream Codes or M3U login. Install from Google Play or the developer's official site only.",
 card="OTT Navigator, Lxtream, Perfect Player and other Android IPTV players compared.",
 body="""
<h2>Android IPTV players compared</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Player</th><th>Best on</th><th>Login</th><th>Highlights</th></tr></thead>
<tbody>
<tr><td>[[tivimate|TiviMate]]</td><td>Android TV, Fire TV</td><td>Xtream, M3U</td><td>Best TV guide; Premium adds recording and multi-view</td></tr>
<tr><td>[[iptv-smarters-pro|IPTV Smarters Pro]]</td><td>Phones, TV</td><td>Xtream, M3U</td><td>Great VOD browsing</td></tr>
<tr><td>OTT Navigator</td><td>Android TV, phones</td><td>Xtream, M3U, portal</td><td>Highly configurable, catch-up, premium tier</td></tr>
<tr><td>Lxtream</td><td>Android TV, Fire TV</td><td>Xtream</td><td>Fast, simple, low memory use</td></tr>
<tr><td>Perfect Player</td><td>Older boxes</td><td>M3U + EPG URL</td><td>Very lightweight, classic layout</td></tr>
<tr><td>Televizo</td><td>Android TV, phones</td><td>Xtream, M3U</td><td>Clean design, catch-up</td></tr>
<tr><td>IPTV Stream Player</td><td>Phones, tablets</td><td>Xtream, M3U</td><td>Easy mobile player</td></tr>
<tr><td>Lazy IPTV Deluxe</td><td>Phones, Android TV</td><td>M3U</td><td>Manage many playlists</td></tr>
<tr><td>[[xciptv|XCIPTV]]</td><td>Fire TV, older boxes</td><td>Xtream, M3U</td><td>Light and stable</td></tr>
<tr><td>[[implayer|IMPlayer]]</td><td>Android TV, Apple</td><td>Xtream, M3U</td><td>Modern, cross-platform</td></tr>
<tr><td>[[stbemu-pro|STBEmu]]</td><td>Android TV, Fire TV</td><td>MAG portal</td><td>MAG emulation</td></tr>
</tbody></table></div>
<p>Others you may see mentioned: Gecko, Flex IPTV, Wise IPTV, SoPlayer and Dream Player. Several of these are tied to specific services; check that they accept standard Xtream Codes or M3U logins before installing. On Windows, MyIPTV Player is a free desktop option; see [[iptv-pc-mac|IPTV on PC]].</p>

<h2>Which Android player should you pick?</h2>
<ul>
<li><strong>Best overall on TV:</strong> TiviMate.</li>
<li><strong>Most control and free features:</strong> OTT Navigator.</li>
<li><strong>Cheap or older box:</strong> Lxtream, Perfect Player or XCIPTV.</li>
<li><strong>Phone or tablet:</strong> IPTV Smarters, IPTV Stream Player or Televizo.</li>
<li><strong>Movies and series:</strong> IPTV Smarters or IBO Player Pro (see [[iptv-vod|VOD]]).</li>
</ul>

<h2>Set up any Android IPTV player</h2>
<ol class="howto">
<li>Install the player from Google Play (or the official site via [[downloader-app-iptv|Downloader]] on Fire TV).</li>
<li>Choose Xtream Codes (sometimes called \u201cXC\u201d or \u201cXtream API\u201d) or M3U.</li>
<li>Enter your Mojo4K server, username and password, or paste the M3U link.</li>
<li>If the app uses M3U, add the EPG URL from your welcome email for the TV guide.</li>
<li>Set favourites and hide unused groups.</li>
</ol>

<h2>What about CloudStream?</h2>
<p>CloudStream (often searched as “cloud stream”) is an open-source Android media app driven by community extensions. It isn't a dedicated live-TV player, and many of its extensions pull from unlicensed sources. For live channels with a proper TV guide, catch-up and your own subscription, a dedicated IPTV player is the better choice.</p>

<h2>What about Stremio?</h2>
<p>Stremio is a media centre that can load IPTV playlists through add-ons. It's better known for on-demand content than live TV, and many third-party add-ons stream unlicensed content. For live channels and an EPG, a dedicated IPTV player is a better fit.</p>
""",
 faqs=[
  ("What is the best IPTV player for Android?", "TiviMate on Android TV, and IPTV Smarters or Televizo on phones. OTT Navigator is the most powerful free alternative."),
  ("Is OTT Navigator better than TiviMate?", "OTT Navigator offers more settings and many free features; TiviMate has a cleaner, faster guide. Both work with Mojo4K."),
  ("What is the lightest IPTV player for an old Android box?", "Lxtream, Perfect Player and XCIPTV all run well on low-memory devices."),
  ("Do Android IPTV players include channels?", "No. They're players. You add a subscription such as Mojo4K."),
 ],
 related=["iptv-apps", "tivimate", "iptv-smarters-pro", "xciptv", "implayer", "iptv-android-tv", "downloader-app-iptv", "iptv-free-trial"],
),
]
