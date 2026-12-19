# Device hub + device pages (protected class)
DEV = "iptv-devices"
PAGES = [
dict(
 slug="iptv-devices", nav="IPTV devices", cluster="Devices hub", schema="CollectionPage", img="family-feud", pos="center 30%",
 children=["iptv-firestick", "iptv-box", "formuler-z11", "mag-box-iptv", "iptv-android-tv", "iptv-samsung-tv", "iptv-lg-tv", "iptv-apple-tv", "iptv-roku", "iptv-pc-mac"],
 title="IPTV Devices: Setup Guides for Every TV, Box & Phone",
 desc="Which device is best for IPTV? Setup guides for Firestick, Android boxes, Formuler, MAG, Samsung, LG, Apple TV, Roku, PC and Mac, with the right app for each.",
 h1="IPTV devices: pick your screen, follow the guide",
 eyebrow="Devices hub",
 lede="Mojo4K works on almost anything with a screen and an internet connection. Choose your device for step-by-step setup, the best app to use and fixes for common problems.",
 answer="The best devices for IPTV are Android-based: a Fire TV Stick 4K or 4K Max, an Android TV box like the Formuler Z11 Pro Max or Nvidia Shield, or a Google TV device, because they run TiviMate and every other major player. Samsung and LG smart TVs, Apple TV, iPhone, PCs and MAG boxes also work with the right app.",
 card="Setup guides and app recommendations for every IPTV device.",
 body="""
<h2>Quick recommendations</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>If you have\u2026</th><th>Best app</th><th>Login type</th><th>Guide</th></tr></thead>
<tbody>
<tr><td>Fire TV Stick 4K / 4K Max</td><td>TiviMate</td><td>Xtream Codes or M3U</td><td><a href="/iptv-firestick/">Firestick guide</a></td></tr>
<tr><td>Android TV box / Google TV</td><td>TiviMate</td><td>Xtream Codes or M3U</td><td><a href="/iptv-android-tv/">Android TV guide</a></td></tr>
<tr><td>Formuler Z11 / Z10 / Z8</td><td>MyTVOnline 3</td><td>Xtream Codes or portal</td><td><a href="/formuler-z11/">Formuler guide</a></td></tr>
<tr><td>MAG box</td><td>Built-in portal</td><td>MAG portal (MAC)</td><td><a href="/mag-box-iptv/">MAG guide</a></td></tr>
<tr><td>Samsung smart TV</td><td>IBO Player Pro</td><td>M3U or Xtream</td><td><a href="/iptv-samsung-tv/">Samsung guide</a></td></tr>
<tr><td>LG smart TV</td><td>IBO Player Pro</td><td>M3U or Xtream</td><td><a href="/iptv-lg-tv/">LG guide</a></td></tr>
<tr><td>Apple TV, iPhone, iPad</td><td>IMPlayer / iPlayTV</td><td>Xtream or M3U</td><td><a href="/iptv-apple-tv/">Apple guide</a></td></tr>
<tr><td>Roku</td><td>Use a stick or cast</td><td>\u2014</td><td><a href="/iptv-roku/">Roku guide</a></td></tr>
<tr><td>Windows / Mac</td><td>IPTV Smarters / VLC</td><td>Xtream or M3U</td><td><a href="/iptv-pc-mac/">PC &amp; Mac guide</a></td></tr>
</tbody></table></div>

<h2>Streaming sticks</h2>
<p>The <a href="/iptv-firestick/">Amazon Fire TV Stick</a> is the most popular IPTV device in Canada: cheap, 4K-capable and able to run TiviMate. Google TV devices are a close alternative; see <a href="/iptv-android-tv/">IPTV on Android TV and Google TV</a>.</p>

<h2>IPTV boxes</h2>
<p>A dedicated <a href="/iptv-box/">IPTV box</a> gives more memory, Ethernet and better remotes. Popular choices are the <a href="/formuler-z11/">Formuler Z11 series</a>, Nvidia Shield and Linux-based <a href="/mag-box-iptv/">MAG boxes</a>.</p>

<h2>Smart TVs</h2>
<p>No extra hardware needed: install a player directly on your <a href="/iptv-samsung-tv/">Samsung (Tizen)</a> or <a href="/iptv-lg-tv/">LG (webOS)</a> TV. Sony, TCL, Hisense and Philips TVs running Google TV follow the <a href="/iptv-android-tv/">Android TV guide</a>.</p>

<h2>Apple, Roku and computers</h2>
<p>Apple users have excellent players on tvOS and iOS (<a href="/iptv-apple-tv/">guide</a>). Roku is the one platform that's awkward for IPTV, and we explain the options in our <a href="/iptv-roku/">Roku guide</a>. On a laptop, <a href="/iptv-pc-mac/">Windows and Mac</a> both work, and <a href="/vlc-iptv/">VLC</a> plays an M3U link in seconds.</p>

<h2>Choosing a player app</h2>
<p>Once you know your device, pick a player. Our <a href="/iptv-apps/">IPTV apps guide</a> compares TiviMate, IPTV Smarters Pro, IMPlayer, XCIPTV, Smart IPTV and more.</p>
""",
 faqs=[
  ("What is the best device for IPTV?", "For most people a Fire TV Stick 4K Max or an Android TV box such as the Formuler Z11 Pro Max or Nvidia Shield, because they run TiviMate and every major IPTV player."),
  ("Can I use IPTV on my smart TV without a box?", "Yes. Samsung and LG TVs can run apps like IBO Player Pro, and Google TV models run TiviMate directly."),
  ("Do I need a special IPTV box?", "No. Any compatible streaming stick, smart TV, phone or computer works. A box mainly adds Ethernet, more memory and a better remote."),
  ("How many devices can I use with one subscription?", "You can install the app on as many devices as you like. Your plan sets how many can stream at the same time, from 1 to 5."),
 ],
 related=["iptv-firestick", "iptv-box", "iptv-apps", "formuler-z11", "iptv-samsung-tv", "iptv-apple-tv", "iptv-canada", "iptv-free-trial"],
),

dict(
 slug="iptv-firestick", nav="IPTV on Firestick", cluster="Device", parent=DEV, img="buffalo-bills", pos="60% 25%",
 title="IPTV on Firestick: Setup Guide & Best App (2026)",
 desc="How to set up IPTV on an Amazon Fire TV Stick in 2026: enable apps, install TiviMate or IPTV Smarters with Downloader, add your login and fix buffering.",
 h1="IPTV on Firestick: complete setup guide",
 eyebrow="Amazon Fire TV",
 lede="The Fire TV Stick is the most popular way to watch IPTV in Canada. Here's how to set it up properly in about ten minutes, which model to buy and which app to use.",
 answer="To watch IPTV on a Firestick, enable Developer Options, allow \u201cinstall unknown apps\u201d for the Downloader app, install TiviMate or IPTV Smarters Pro, then enter your Xtream Codes login or M3U link. Use a Fire TV Stick 4K or 4K Max: the newer Fire TV Stick 4K Select runs Amazon's Vega OS and can't install Android player apps.",
 card="Step-by-step setup on Fire TV Stick 4K and 4K Max, with TiviMate or Smarters.",
 body="""
<h2>Which Fire TV Stick is best for IPTV?</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Model</th><th>Max quality</th><th>Runs Android IPTV apps?</th><th>Verdict</th></tr></thead>
<tbody>
<tr><td>Fire TV Stick 4K Max</td><td>4K HDR, Wi-Fi 6E</td><td>Yes (Fire OS)</td><td>Best choice</td></tr>
<tr><td>Fire TV Stick 4K</td><td>4K HDR</td><td>Yes (Fire OS)</td><td>Great value</td></tr>
<tr><td>Fire TV Stick / Lite (HD)</td><td>1080p</td><td>Yes (Fire OS)</td><td>OK for HD only</td></tr>
<tr><td>Fire TV Stick 4K Select</td><td>4K</td><td>No (Vega OS)</td><td>Avoid for IPTV</td></tr>
<tr><td>Fire TV Cube</td><td>4K, Ethernet</td><td>Yes (Fire OS)</td><td>Excellent, pricier</td></tr>
</tbody></table></div>
<p>Amazon launched Vega OS (a Linux-based system) on some newer models. It can't sideload Android apps such as TiviMate, so check the box says Fire OS before buying for IPTV.</p>

<h2>Step 1: Enable Developer Options</h2>
<ol class="howto">
<li>Go to <strong>Settings \u2192 My Fire TV \u2192 About</strong>.</li>
<li>Click on your device name (for example \u201cFire TV Stick 4K Max\u201d) seven times until you see \u201cYou are now a developer\u201d.</li>
<li>Go back to <strong>My Fire TV \u2192 Developer Options</strong>.</li>
</ol>

<h2>Step 2: Install Downloader</h2>
<ol class="howto">
<li>From the home screen, search for <strong>Downloader</strong> (by AFTVnews) and install it from the Amazon Appstore.</li>
<li>Go to <strong>Settings \u2192 My Fire TV \u2192 Developer Options \u2192 Install unknown apps</strong> and turn it on for Downloader.</li>
</ol>

<h2>Step 3: Install your IPTV player</h2>
<p>Open Downloader and enter the official download address of your chosen player (we send the links with your login). Our recommendations:</p>
<ul>
<li><a href="/tivimate/">TiviMate</a>: the best TV-style interface on Fire TV, with an excellent EPG.</li>
<li><a href="/iptv-smarters-pro/">IPTV Smarters Pro</a>: simple, free and familiar.</li>
<li><a href="/implayer/">IMPlayer</a> or <a href="/xciptv/">XCIPTV</a>: good alternatives.</li>
</ul>
<p class="note"><b>Safety tip</b>Only install apps from their developers' official sites. Avoid \u201cmodded\u201d or \u201cpremium unlocked\u201d APKs: they're a common source of malware.</p>

<h2>Step 4: Add your Mojo4K login</h2>
<ol class="howto">
<li>Open the player and choose <strong>Add playlist</strong> (TiviMate) or <strong>Login with Xtream Codes API</strong> (Smarters).</li>
<li>Enter the server URL, username and password from your welcome email, or paste the M3U link.</li>
<li>Wait for channels and the EPG to load, then add your favourites.</li>
</ol>
<p>New to these formats? See <a href="/xtream-codes-iptv/">Xtream Codes explained</a> and <a href="/iptv-m3u-playlist/">M3U playlists explained</a>.</p>

<h2>Best settings for smooth playback</h2>
<ul>
<li>Use the 5 GHz Wi-Fi network, or an Amazon Ethernet adapter.</li>
<li>In TiviMate, set <strong>Settings \u2192 Playback \u2192 Buffer size</strong> to Medium or Large.</li>
<li>Turn off <strong>Settings \u2192 Preferences \u2192 Data monitoring</strong> and app usage data collection to save resources.</li>
<li>Clear background apps and restart the stick weekly.</li>
</ul>

<h2>Firestick IPTV troubleshooting</h2>
<h3>\u201cApp not installed\u201d</h3>
<p>Check \u201cInstall unknown apps\u201d is enabled for Downloader and that you have free storage (Settings \u2192 My Fire TV \u2192 About \u2192 Storage).</p>
<h3>Buffering or freezing</h3>
<p>Run a speed test in Downloader's browser, switch to 5 GHz and increase buffer size. Full checklist: <a href="/iptv-buffering-fix/">IPTV buffering fix</a>.</p>
<h3>No EPG</h3>
<p>Update the EPG in your player settings and make sure the time zone on the stick is correct.</p>
{{cta}}
""",
 faqs=[
  ("What is the best IPTV app for Firestick?", "TiviMate is the most popular IPTV player on Firestick for its TV-guide layout. IPTV Smarters Pro is a good free alternative."),
  ("Is the Firestick good for IPTV?", "Yes. The Fire TV Stick 4K and 4K Max handle 4K IPTV well and run all the major Android player apps."),
  ("Why can't I install IPTV apps on my new Fire TV Stick?", "Some newer models, such as the Fire TV Stick 4K Select, run Vega OS instead of Fire OS and can't sideload Android apps. Use a Fire OS model like the 4K or 4K Max."),
  ("Do I need a VPN on Firestick for IPTV?", "It's not required for Mojo4K. Some users add one for privacy; test without it first, as a VPN can reduce speed."),
  ("How do I install TiviMate on a Firestick?", "Enable Developer Options, allow unknown apps for Downloader, then download TiviMate from its official site using Downloader. Our TiviMate guide has the full steps."),
 ],
 related=["tivimate", "iptv-smarters-pro", "iptv-buffering-fix", "iptv-android-tv", "4k-iptv", "iptv-devices", "xtream-codes-iptv", "iptv-free-trial"],
),

dict(
 slug="iptv-box", nav="IPTV box", cluster="Device", parent=DEV, img="brooklyn-nets", pos="center",
 title="Best IPTV Box 2026: Android & 4K Boxes Compared",
 desc="Choosing an IPTV box in 2026: Android TV boxes vs Linux MAG boxes, the best 4K models (Formuler, Nvidia Shield, onn), prices and what to avoid.",
 h1="Best IPTV box in 2026: what to buy and what to avoid",
 eyebrow="IPTV boxes",
 lede="An IPTV box is a small streaming computer for your TV. The right one makes IPTV feel like premium cable; the wrong one, usually a no-name box with a \u201cfree\u201d service preloaded, is a headache.",
 answer="The best IPTV boxes in 2026 are certified Android TV or Google TV boxes with 4K HEVC support, at least 2 GB of RAM and Ethernet, such as the Formuler Z11 Pro Max, Nvidia Shield TV or onn 4K Pro. Buy the box and the IPTV subscription separately, and avoid uncertified boxes sold with a service \u201cincluded\u201d.",
 card="Android vs MAG boxes, the best 4K models and the boxes to avoid.",
 body="""
<h2>What is an IPTV box?</h2>
<p>An IPTV box (or set-top box, STB) connects to your TV by HDMI and runs a player app that streams your channels. It doesn't include channels by itself: you add a subscription such as Mojo4K. Boxes generally beat built-in smart TV apps on speed, memory, remote control and app choice.</p>

<h2>Android TV boxes vs Linux boxes</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th></th><th>Android TV / Google TV boxes</th><th>Linux boxes (MAG, some TVIP)</th></tr></thead>
<tbody>
<tr><td>Apps</td><td>Any player: TiviMate, Smarters, IMPlayer, plus Netflix, YouTube</td><td>Built-in portal interface only</td></tr>
<tr><td>Login</td><td>Xtream Codes, M3U or portal (via STBEmu)</td><td>MAG portal tied to MAC address</td></tr>
<tr><td>Ease of use</td><td>Very flexible</td><td>Very simple, cable-box feel</td></tr>
<tr><td>Examples</td><td>Formuler Z11, Nvidia Shield, onn 4K Pro, Xiaomi box, BuzzTV</td><td>MAG 524, MAG 322, TVIP S-Box</td></tr>
</tbody></table></div>

<h2>Best IPTV boxes in 2026</h2>
<h3>Formuler Z11 Pro Max: best dedicated IPTV box</h3>
<p>Built for IPTV, with the MyTVOnline 3 interface, a remote with a proper guide button and Wi-Fi 6. Full guide: <a href="/formuler-z11/">Formuler Z11 IPTV setup</a>.</p>
<h3>Nvidia Shield TV / Shield Pro: most powerful</h3>
<p>Older hardware but still the smoothest Android TV experience, with excellent upscaling and frame-rate matching. See <a href="/iptv-android-tv/">Android TV setup</a>.</p>
<h3>onn 4K Pro and Google TV Streamer: best value Google TV</h3>
<p>Certified Google TV devices with 4K, good remotes and access to the Play Store. Google discontinued the Chromecast in 2024; the Google TV Streamer replaces it.</p>
<h3>Fire TV Cube: best Amazon option</h3>
<p>Ethernet built in and fast. For the stick versions see <a href="/iptv-firestick/">IPTV on Firestick</a>.</p>
<h3>MAG 524: best plug-and-play Linux box</h3>
<p>For people who just want channels and a guide. See <a href="/mag-box-iptv/">MAG box IPTV setup</a>.</p>

<h2>What to look for when buying</h2>
<ul>
<li><strong>4K + HEVC (H.265) decoding</strong> for <a href="/4k-iptv/">4K IPTV</a>.</li>
<li><strong>2 GB RAM minimum</strong>, 4 GB preferred for smooth EPG scrolling.</li>
<li><strong>Gigabit Ethernet</strong> or at least Wi-Fi 5/6.</li>
<li><strong>Google certification</strong> (Android TV / Google TV logo) for security updates and the Play Store.</li>
<li><strong>A remote with number keys and a guide button</strong> if you zap a lot.</li>
</ul>

<h2>\u201cIPTV box with subscription included\u201d: why to be careful</h2>
<p>Boxes sold with a service preloaded (often on marketplaces, at a premium price) tie your TV to whatever service the seller chose. If that service disappears, the box often becomes useless, and uncertified boxes rarely receive security updates. Buy a reputable box from a regular retailer and choose your subscription separately so you can switch at any time.</p>

<h2>Where to buy an IPTV box in Canada</h2>
<p>Expect roughly $50 to $100 for a Google TV or Fire TV device, $150 to $250 for a Formuler Z11 model and more for an Nvidia Shield Pro. Prices vary by retailer; Best Buy, Amazon.ca and Walmart carry the mainstream models, while Formuler and MAG are sold through specialist dealers.</p>
{{plans}}
""",
 faqs=[
  ("What is the best IPTV box?", "For a dedicated IPTV experience the Formuler Z11 Pro Max is a favourite. Nvidia Shield is the most powerful Android TV box, and onn 4K Pro or Google TV Streamer give the best value."),
  ("Does an IPTV box include channels?", "No. A box is just the hardware. You add an IPTV subscription and enter the login in a player app."),
  ("Is an Android box better than a MAG box?", "Android boxes are more flexible and run any player app plus Netflix and YouTube. MAG boxes are simpler and feel like a classic cable box."),
  ("Should I buy an IPTV box with a subscription included?", "We don't recommend it. Buying the box and service separately lets you change provider and get security updates on a certified device."),
  ("Do I need 4K in an IPTV box?", "If you have a 4K TV, yes. Choose a box with 4K HEVC decoding to watch 4K channels."),
 ],
 related=["formuler-z11", "mag-box-iptv", "iptv-android-tv", "iptv-firestick", "4k-iptv", "iptv-devices", "tivimate", "stbemu-pro"],
),

dict(
 slug="formuler-z11", nav="Formuler Z11", cluster="Device", parent=DEV, img="nhl-composite", pos="center 30%",
 title="Formuler Z11 Pro Max IPTV Setup with MyTVOnline 3",
 desc="Set up IPTV on a Formuler Z11, Z11 Pro or Z11 Pro Max with MyTVOnline 3: add your portal, load the EPG, best settings, and how it compares to the Z8 and Z10.",
 h1="Formuler Z11 Pro Max: IPTV setup with MyTVOnline 3",
 eyebrow="Formuler",
 lede="The Formuler Z11 family is the box IPTV enthusiasts recommend most. Here's how to set it up with Mojo4K, which model to choose and the settings that make it shine.",
 answer="To set up IPTV on a Formuler Z11, open MyTVOnline 3, choose Add Portal, select Xtream Codes (or enter the M3U or MAC portal URL), type the server, username and password from your Mojo4K email, then let the channels and EPG load. The Z11 Pro Max is the model to buy, with more memory and Wi-Fi 6.",
 card="MyTVOnline 3 setup on Formuler Z11, Z11 Pro and Z11 Pro Max.",
 body="""
<h2>Formuler Z11 models compared</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Model</th><th>Who it's for</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Z11 Pro Max</td><td>Most buyers</td><td>4 GB RAM, 32 GB storage, Wi-Fi 6, gigabit Ethernet; smoothest EPG</td></tr>
<tr><td>Z11 Pro</td><td>Budget</td><td>Less memory than Pro Max; fine for one main TV</td></tr>
<tr><td>Z10 Pro Max / Z10 SE</td><td>Older generation</td><td>Still capable; fewer future updates</td></tr>
<tr><td>Z8 / Z8 Pro</td><td>Older generation</td><td>Works with MyTVOnline, slower interface</td></tr>
</tbody></table></div>
<p>Specifications vary between hardware revisions; check Formuler's official spec sheet for the exact unit you're buying. Formuler's naming also includes the compact Z Nano and Z Neo models aimed at entry-level buyers.</p>

<h2>What is MyTVOnline 3?</h2>
<p>MyTVOnline 3 (MYTVOnline 3) is Formuler's own IPTV player, pre-installed on Z11 boxes. It gives you a cable-style channel list, a full TV guide, catch-up, recording to USB storage and support for Xtream Codes, M3U and MAC-based portals in one app.</p>

<h2>Set up Mojo4K on MyTVOnline 3</h2>
<ol class="howto">
<li>Connect the Z11 by Ethernet if you can, then open <strong>MyTVOnline 3</strong> from the home screen.</li>
<li>Select <strong>Add Portal</strong> (or the + icon on the portal list).</li>
<li>Choose <strong>Xtream Codes</strong> as the portal type. Enter a nickname (\u201cMojo4K\u201d), the server URL, your username and your password.</li>
<li>Alternatively choose <strong>M3U</strong> and paste your playlist URL, or use the <strong>MAC</strong> portal option and send us your box's MAC address (shown on the Add Portal screen).</li>
<li>Press <strong>Connect</strong>. Channels load first, then the EPG.</li>
<li>Open the guide, press the menu button and add favourite groups for quicker zapping.</li>
</ol>

<h2>Best settings on the Formuler Z11</h2>
<ul>
<li><strong>Display:</strong> Settings \u2192 Display \u2192 set resolution to your TV (2160p for 4K TVs) and enable auto frame-rate if offered.</li>
<li><strong>Buffer:</strong> in MyTVOnline 3 settings, increase the buffer if streams stutter.</li>
<li><strong>EPG:</strong> set the EPG time offset to match your province.</li>
<li><strong>Recording:</strong> plug in a USB drive formatted to the box's supported format to record programmes.</li>
</ul>

<h2>Using other apps on the Z11</h2>
<p>The Z11 runs Android TV, so you can also install <a href="/tivimate/">TiviMate</a>, <a href="/iptv-smarters-pro/">IPTV Smarters Pro</a> or <a href="/implayer/">IMPlayer</a> from the Play Store if you prefer their interface.</p>

<h2>Troubleshooting</h2>
<h3>\u201cAuthentication failed\u201d</h3>
<p>Double-check the server URL includes the port number and there are no spaces in the username or password.</p>
<h3>Buffering</h3>
<p>Switch to Ethernet and see our <a href="/iptv-buffering-fix/">buffering checklist</a>.</p>
<h3>EPG missing</h3>
<p>Refresh the portal (long-press it \u2192 Update) and check the time zone.</p>

<h2>Formuler Z11 vs other IPTV boxes</h2>
<p>Compared with a Fire TV Stick, the Z11 has more memory, Ethernet and an IPTV-focused remote. Compared with a <a href="/mag-box-iptv/">MAG box</a>, it runs any Android app. Our <a href="/iptv-box/">best IPTV box guide</a> compares all the options.</p>
""",
 faqs=[
  ("Which Formuler box is best for IPTV?", "The Formuler Z11 Pro Max is the best current choice thanks to its extra memory, Wi-Fi 6 and MyTVOnline 3."),
  ("How do I add IPTV to MyTVOnline 3?", "Open MyTVOnline 3, choose Add Portal, select Xtream Codes, M3U or MAC, enter your Mojo4K details and press Connect."),
  ("Does the Formuler Z11 support 4K IPTV?", "Yes. The Z11 series decodes 4K HEVC streams, so it can play Mojo4K's 4K channels on a 4K TV."),
  ("Can I install TiviMate on a Formuler?", "Yes. Formuler Z11 boxes run Android TV and can install TiviMate and other players from the Play Store."),
  ("What's the difference between Formuler Z11 Pro and Pro Max?", "The Pro Max has more RAM and storage and faster Wi-Fi, which makes the guide and app switching noticeably smoother."),
 ],
 related=["iptv-box", "mag-box-iptv", "tivimate", "iptv-android-tv", "4k-iptv", "xtream-codes-iptv", "iptv-devices", "iptv-free-trial"],
),

dict(
 slug="mag-box-iptv", nav="MAG box", cluster="Device", parent=DEV, img="hockey-canada", pos="center 30%",
 title="MAG Box IPTV Setup: MAG 524, 322 & 254 Portal Guide",
 desc="How to set up IPTV on an Infomir MAG box (MAG 524, 424, 322, 254): find your MAC address, add the portal URL, fix common errors and choose the right model.",
 h1="MAG box IPTV setup: portal guide for every model",
 eyebrow="Infomir MAG",
 lede="MAG boxes from Infomir are the closest thing to a classic cable box in the IPTV world: plug in, add a portal and you have channels and a guide. Here's how.",
 answer="To set up IPTV on a MAG box, send us the box's MAC address (on the sticker underneath or in Settings \u2192 Device info). We register it and send you a portal URL. On the box go to Settings \u2192 Servers \u2192 Portals, enter the URL as Portal 1, save and restart. The channel list and guide load automatically.",
 card="Portal setup and MAC address registration for Infomir MAG boxes.",
 body="""
<h2>Which MAG box do you have?</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Model</th><th>Max resolution</th><th>Codec</th><th>Status</th></tr></thead>
<tbody>
<tr><td>MAG 524 / 524w3</td><td>4K</td><td>HEVC</td><td>Current, recommended</td></tr>
<tr><td>MAG 424 / 424w3</td><td>4K</td><td>HEVC</td><td>Good</td></tr>
<tr><td>MAG 322 / 322w1</td><td>1080p</td><td>HEVC</td><td>Fine for HD/FHD</td></tr>
<tr><td>MAG 254 / 256 / 250</td><td>1080p</td><td>H.264 only</td><td>Old; some streams won't play</td></tr>
</tbody></table></div>
<p>Models ending in \u201cw\u201d have built-in Wi-Fi. For 4K channels you need a 4K model such as the MAG 524.</p>

<h2>Step 1: Find your MAC address</h2>
<p>Look for the label on the bottom of the box (a code starting with <code>00:1A:79</code>), or go to <strong>Settings \u2192 Device info</strong>. Send it to us when you request your <a href="/iptv-free-trial/">trial</a> or plan; we link your subscription to it.</p>

<h2>Step 2: Add the portal</h2>
<ol class="howto">
<li>From the home screen open <strong>Settings</strong> (or press SETUP on the remote).</li>
<li>Go to <strong>Servers \u2192 Portals</strong>.</li>
<li>Set <strong>Portal 1 name</strong> to \u201cMojo4K\u201d and <strong>Portal 1 URL</strong> to the address in your email.</li>
<li>Save with OK, then go back and choose <strong>Restart portal</strong>.</li>
</ol>

<h2>Step 3: Watch</h2>
<p>After the restart you'll see the Mojo4K portal with TV, video club (VOD), and the TV guide. Press the <strong>EPG</strong> or <strong>Guide</strong> key to browse what's on.</p>

<h2>Common MAG errors and fixes</h2>
<h3>\u201cSTB blocked\u201d or \u201cMAC not registered\u201d</h3>
<p>The MAC address on your subscription doesn't match the box. Re-check every character and contact support.</p>
<h3>Stuck on \u201cLoading portal\u201d</h3>
<p>Check the portal URL (including <code>/c/</code> at the end if it was in your email), then restart the box and router.</p>
<h3>Buffering</h3>
<p>Use Ethernet; older MAG Wi-Fi is weak. More in our <a href="/iptv-buffering-fix/">buffering guide</a>.</p>
<h3>Some channels won't play on a MAG 254</h3>
<p>The MAG 254 can't decode HEVC. Choose the H.264/HD version of the channel or upgrade to a MAG 524.</p>

<h2>No MAG box? Emulate one</h2>
<p>If you have an Android device you can use the same portal login with <a href="/stbemu-pro/">STBEmu Pro</a>, and <a href="/formuler-z11/">Formuler boxes</a> accept MAC portals in MyTVOnline 3.</p>

<h2>MAG vs Android boxes</h2>
<p>MAG boxes are simple and reliable but only run the portal. If you also want Netflix, YouTube or a choice of players, compare models in our <a href="/iptv-box/">IPTV box guide</a>.</p>
""",
 faqs=[
  ("How do I set up IPTV on a MAG box?", "Send us your MAC address, then go to Settings \u2192 Servers \u2192 Portals, enter the portal URL we provide as Portal 1, save and restart the portal."),
  ("Where is the MAC address on a MAG box?", "On the label underneath the box, or in Settings \u2192 Device info. Infomir MAC addresses start with 00:1A:79."),
  ("Which MAG box is best for 4K IPTV?", "The MAG 524 (or 524w3 with Wi-Fi) is the best current model for 4K HEVC streams."),
  ("Can I use a MAG portal without a MAG box?", "Yes. STBEmu on Android and MyTVOnline on Formuler boxes can use MAC portal logins."),
  ("Why does my MAG box say STB blocked?", "The box's MAC address isn't registered to an active subscription. Check the MAC with support."),
 ],
 related=["stbemu-pro", "formuler-z11", "iptv-box", "iptv-buffering-fix", "iptv-devices", "xtream-codes-iptv", "iptv-free-trial", "iptv-subscription"],
),

dict(
 slug="iptv-samsung-tv", nav="Samsung TV", cluster="Device", parent=DEV, img="family-feud", pos="center 30%",
 title="IPTV on Samsung Smart TV (Tizen): Best Apps & Setup",
 desc="How to watch IPTV on a Samsung smart TV in 2026: the best Tizen apps (IBO Player Pro, Smart IPTV, Flix IPTV), activation steps, and fixes for common errors.",
 h1="IPTV on Samsung smart TV: apps and setup",
 eyebrow="Samsung Tizen",
 lede="You don't need a box to watch IPTV on a Samsung TV. Install a player from the Samsung Apps store, add your playlist and you're watching in minutes.",
 answer="To watch IPTV on a Samsung smart TV, install a player such as IBO Player Pro, Smart IPTV or Flix IPTV from the Samsung Apps store, note the device MAC and key the app shows, add your Mojo4K M3U link or Xtream login on the app's website, then restart the app. IBO Player Pro is included free for a year with our annual plan.",
 card="Best Tizen apps and step-by-step setup on Samsung smart TVs.",
 body="""
<h2>Best IPTV apps for Samsung TVs</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>App</th><th>Cost</th><th>Highlights</th></tr></thead>
<tbody>
<tr><td>IBO Player Pro</td><td>Paid after trial (free 1 year with Mojo4K yearly plan)</td><td>Modern interface, EPG, VOD, Xtream and M3U</td></tr>
<tr><td><a href="/smart-iptv/">Smart IPTV (SIPTV)</a></td><td>One-time activation per TV</td><td>Lightweight, long-running app, M3U only</td></tr>
<tr><td><a href="/flix-iptv/">Flix IPTV</a></td><td>Paid after trial</td><td>Customisable themes, Xtream and M3U</td></tr>
<tr><td><a href="/iptv-smarters-pro/">IPTV Smarters Pro</a></td><td>Varies</td><td>Availability on Samsung has changed over time and by region</td></tr>
</tbody></table></div>
<p>App availability in the Samsung store differs by TV model year and region. If one isn't listed, try another from the table, or add a <a href="/iptv-firestick/">Fire TV Stick</a>, which unlocks TiviMate.</p>

<h2>Setup with IBO Player Pro</h2>
<ol class="howto">
<li>Press <strong>Home</strong> on the remote, open <strong>Apps</strong> and search for <strong>IBO Player Pro</strong>. Install and open it.</li>
<li>Note the <strong>MAC address</strong> and <strong>device key</strong> shown on screen.</li>
<li>On your phone or computer, open the app's official website, go to the playlist upload page and enter the MAC and key.</li>
<li>Add your Mojo4K playlist: paste the M3U URL, or choose Xtream and enter server, username and password.</li>
<li>Restart the app on the TV. Your channels, EPG and VOD will appear.</li>
</ol>

<h2>Setup with Smart IPTV</h2>
<p>Smart IPTV works the same way: install the app, note its MAC, upload your M3U link on the SIPTV website and restart the app. See our <a href="/smart-iptv/">Smart IPTV guide</a> for details.</p>

<h2>Which Samsung TVs work?</h2>
<p>Samsung smart TVs running Tizen OS (roughly 2017 models onward) support the apps above. Older models have fewer apps and slower processors. For 4K channels make sure the TV is 4K and connected at 25 Mbps or more (<a href="/4k-iptv/">4K requirements</a>).</p>

<h2>Troubleshooting on Samsung</h2>
<h3>App not found in the store</h3>
<p>Some apps are region-locked. Try another player or add a streaming stick.</p>
<h3>\u201cPlaylist not loaded\u201d</h3>
<p>Re-check the MAC and key on the upload page, then fully restart the TV (hold the power button until the logo appears).</p>
<h3>Buffering on Wi-Fi</h3>
<p>Samsung TV Wi-Fi chips are often weaker than a router's range suggests. Use Ethernet if possible. More in <a href="/iptv-buffering-fix/">IPTV buffering fix</a>.</p>
{{cta}}
""",
 faqs=[
  ("What is the best IPTV app for Samsung smart TV?", "IBO Player Pro is a strong all-round choice with Xtream and M3U support, and Mojo4K's yearly plan includes it free for a year. Smart IPTV and Flix IPTV are popular alternatives."),
  ("Is IPTV Smarters Pro available on Samsung TVs?", "Its availability in the Samsung store has varied by region and model year. If you can't find it, use IBO Player Pro or Flix IPTV."),
  ("Do I need a box for IPTV on a Samsung TV?", "No. Tizen smart TVs can run IPTV player apps directly. A box only adds more app choices like TiviMate."),
  ("How do I add an M3U playlist on Samsung TV?", "Install a player, note the MAC address it shows, and upload your M3U link on the player's website using that MAC. Then restart the app."),
  ("Why does IPTV buffer on my Samsung TV?", "Most often weak Wi-Fi. Use Ethernet, restart the router and TV, and choose the FHD version of a channel if your connection dips."),
 ],
 related=["iptv-lg-tv", "smart-iptv", "flix-iptv", "iptv-smarters-pro", "iptv-firestick", "iptv-devices", "iptv-m3u-playlist", "iptv-free-trial"],
),

dict(
 slug="iptv-lg-tv", nav="LG TV", cluster="Device", parent=DEV, img="yellowstone", pos="center 35%",
 title="IPTV on LG Smart TV (webOS): Best Apps & Setup Guide",
 desc="Watch IPTV on an LG smart TV with webOS: best apps from the LG Content Store, how to add your playlist with the MAC address, and fixes for common problems.",
 h1="IPTV on LG smart TV (webOS)",
 eyebrow="LG webOS",
 lede="LG's webOS TVs run several good IPTV players straight from the LG Content Store, so a separate box is optional.",
 answer="To watch IPTV on an LG smart TV, open the LG Content Store, install a player such as IBO Player Pro, Smart IPTV or Flix IPTV, note the MAC address and key it displays, upload your Mojo4K M3U or Xtream details on the app's website, then restart the app.",
 card="Best webOS apps and playlist setup on LG smart TVs.",
 body="""
<h2>Best IPTV apps for LG webOS</h2>
<ul>
<li><strong>IBO Player Pro</strong>: polished interface with EPG and VOD; free for a year with the Mojo4K yearly plan.</li>
<li><strong><a href="/smart-iptv/">Smart IPTV</a></strong>: lightweight, one-time activation per TV.</li>
<li><strong><a href="/flix-iptv/">Flix IPTV</a></strong>: customisable and supports Xtream logins.</li>
<li><strong>Other players</strong> such as Net IPTV and SS IPTV are also available in many regions.</li>
</ul>

<h2>Step-by-step setup</h2>
<ol class="howto">
<li>Press the <strong>Home</strong> button and open the <strong>LG Content Store</strong> (Apps).</li>
<li>Search for your chosen player and install it.</li>
<li>Open the app and write down the <strong>MAC address</strong> and <strong>key</strong>.</li>
<li>On a phone or computer, go to the player's official website and open the playlist upload page.</li>
<li>Enter the MAC and key, then your Mojo4K M3U link or Xtream server, username and password.</li>
<li>Restart the app on the TV to load channels and the guide.</li>
</ol>

<h2>Which LG TVs are supported?</h2>
<p>Most LG smart TVs on webOS 3.0 or newer (roughly 2016 onward) run current IPTV players. Newer OLED and QNED models handle 4K HEVC streams very well; check <a href="/4k-iptv/">4K requirements</a>.</p>

<h2>Tips for LG TVs</h2>
<ul>
<li>Turn off <strong>Quick Start+</strong> occasionally (or unplug the TV for a minute) to clear memory if apps slow down.</li>
<li>Use Ethernet for 4K.</li>
<li>Set the TV's time zone correctly so the EPG lines up.</li>
</ul>

<h2>Troubleshooting</h2>
<h3>App not in the LG Content Store</h3>
<p>Availability varies by country and webOS version. Try another player or add a <a href="/iptv-firestick/">Fire TV Stick</a> or <a href="/iptv-android-tv/">Google TV device</a>.</p>
<h3>Channels load but won't play</h3>
<p>Try the FHD or HD version of the channel. If none play, check your login is active and see <a href="/iptv-buffering-fix/">our troubleshooting guide</a>.</p>
<p>Have a Samsung instead? See <a href="/iptv-samsung-tv/">IPTV on Samsung TV</a>.</p>
""",
 faqs=[
  ("What is the best IPTV app for LG TV?", "IBO Player Pro, Smart IPTV and Flix IPTV are the most popular webOS players. IBO Player Pro comes free for a year with Mojo4K's yearly plan."),
  ("Can I install TiviMate on an LG TV?", "No. TiviMate is Android-only. On LG use a webOS player, or connect a Fire TV Stick or Google TV device to run TiviMate."),
  ("How do I add an M3U link on LG webOS?", "Install a player, note its MAC address and key, and upload your M3U link on the player's website. Restart the app to load it."),
  ("Does IPTV work on older LG TVs?", "Most webOS 3.0 and newer TVs work. Older Netcast models have very limited app support."),
 ],
 related=["iptv-samsung-tv", "smart-iptv", "flix-iptv", "iptv-firestick", "iptv-android-tv", "iptv-devices", "iptv-m3u-playlist", "iptv-free-trial"],
),

dict(
 slug="iptv-apple-tv", nav="Apple TV & iPhone", cluster="Device", parent=DEV, img="scarface", pos="center 30%",
 title="IPTV on Apple TV, iPhone & iPad: Best Apps (2026)",
 desc="Watch IPTV on Apple TV 4K, iPhone and iPad: best App Store players (IMPlayer, iPlayTV, IPTVX, Smarters), setup steps, and why TiviMate isn't available.",
 h1="IPTV on Apple TV, iPhone and iPad",
 eyebrow="Apple tvOS & iOS",
 lede="Apple devices have some of the best-designed IPTV players available, and no sideloading is needed: everything comes from the App Store.",
 answer="To watch IPTV on Apple TV, iPhone or iPad, install a player from the App Store such as IMPlayer, iPlayTV, IPTVX or IPTV Smarters, then add your Mojo4K Xtream Codes login or M3U link. Apple TV 4K plays 4K HEVC streams. TiviMate isn't available for Apple devices; its iPhone companion app only manages an Android installation.",
 card="The best App Store players for Apple TV 4K, iPhone and iPad.",
 body="""
<h2>Best IPTV apps for Apple devices</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>App</th><th>Apple TV</th><th>iPhone / iPad</th><th>Notes</th></tr></thead>
<tbody>
<tr><td><a href="/implayer/">IMPlayer</a></td><td>Yes</td><td>Yes</td><td>Clean TV-guide layout, premium tier</td></tr>
<tr><td>iPlayTV</td><td>Yes</td><td>Yes</td><td>Native Apple design, very smooth on tvOS</td></tr>
<tr><td>IPTVX</td><td>Yes</td><td>Yes</td><td>Polished, Netflix-style VOD browsing</td></tr>
<tr><td><a href="/iptv-smarters-pro/">IPTV Smarters</a></td><td>Varies</td><td>Yes</td><td>Familiar interface across platforms</td></tr>
<tr><td>GSE Smart IPTV</td><td>Yes</td><td>Yes</td><td>Veteran player, many options</td></tr>
</tbody></table></div>

<h2>Setup on Apple TV</h2>
<ol class="howto">
<li>Open the <strong>App Store</strong> on Apple TV and install your chosen player.</li>
<li>Open it and choose <strong>Add playlist</strong> or <strong>Add Xtream Codes</strong>.</li>
<li>Enter your Mojo4K server URL, username and password (or the M3U link). Typing on the Apple TV is easier with the Remote feature in your iPhone's Control Centre.</li>
<li>Wait for channels and EPG to load, then pin favourites.</li>
</ol>

<h2>Setup on iPhone and iPad</h2>
<p>Install the same player on iOS, add your login and you can watch anywhere on Wi-Fi or mobile data. Many players sync favourites between iPhone and Apple TV via iCloud. On mobile data, choose HD channels to save data.</p>

<h2>Apple TV 4K and 4K IPTV</h2>
<p>Apple TV 4K (2nd and 3rd generation) decodes HEVC 4K and HDR. Enable <strong>Settings \u2192 Video and Audio \u2192 Match Content \u2192 Match Dynamic Range and Match Frame Rate</strong> for the best sports playback. See <a href="/4k-iptv/">4K IPTV</a>.</p>

<h2>Why isn't TiviMate on Apple TV?</h2>
<p><a href="/tivimate/">TiviMate</a> is developed only for Android. The \u201cTiviMate Companion\u201d app on iPhone is for managing your TiviMate Premium account, not watching. Apple users get an equally good experience with iPlayTV or IPTVX.</p>

<h2>Casting and AirPlay</h2>
<p>Most iOS players support AirPlay, so you can send a channel from your iPhone to an AirPlay-compatible TV, including many Samsung, LG and Roku models. That's also the easiest workaround for <a href="/iptv-roku/">IPTV on Roku</a>.</p>
""",
 faqs=[
  ("What is the best IPTV app for Apple TV?", "iPlayTV, IPTVX and IMPlayer are the most polished tvOS players. All support Xtream Codes and M3U playlists."),
  ("Can I use TiviMate on Apple TV or iPhone?", "No. TiviMate is Android-only. The iPhone companion app manages TiviMate Premium but doesn't play channels."),
  ("Does Apple TV support 4K IPTV?", "Yes. Apple TV 4K plays 4K HEVC IPTV streams with HDR."),
  ("Can I watch IPTV on my iPhone on mobile data?", "Yes. Any iOS player works on mobile data. Choose HD channels to reduce data use."),
 ],
 related=["implayer", "iptv-smarters-pro", "iptv-roku", "4k-iptv", "iptv-devices", "iptv-pc-mac", "xtream-codes-iptv", "iptv-free-trial"],
),

dict(
 slug="iptv-roku", nav="IPTV on Roku", cluster="Device", parent=DEV, img="yellowstone", pos="center 35%",
 title="IPTV on Roku: What Works in 2026 (Honest Guide)",
 desc="Can you watch IPTV on Roku? The honest answer for 2026: why Roku limits IPTV players, the screen-mirroring and AirPlay workarounds, and the better $40 alternative.",
 h1="IPTV on Roku: what actually works",
 eyebrow="Roku",
 lede="Roku is a great streaming platform, but it's the hardest one for IPTV. Here's the honest picture and the options that work.",
 answer="Roku doesn't allow sideloading, and its Channel Store has few reliable M3U or Xtream players, so IPTV on Roku is limited. The workable options are AirPlay or screen mirroring from a phone running an IPTV app, or, the solution we recommend, plugging a Fire TV Stick 4K or Google TV device into a spare HDMI port on your Roku TV.",
 card="Why Roku is tricky for IPTV and the workarounds that actually work.",
 body="""
<h2>Why Roku is difficult for IPTV</h2>
<p>Roku runs its own closed operating system. Unlike Android TV or Fire OS, you can't install apps from outside the Roku Channel Store, and Roku has removed many IPTV player channels over the years. Players that do appear tend to come and go, and some have been low-quality copies using well-known app names. We don't recommend relying on them.</p>

<h2>Option 1: AirPlay from iPhone or iPad</h2>
<p>Most Roku 4K devices and Roku TVs support Apple AirPlay. Install an IPTV player on your iPhone (see <a href="/iptv-apple-tv/">Apple IPTV apps</a>), start a channel and tap the AirPlay icon to send it to your Roku.</p>

<h2>Option 2: Screen mirroring from Android</h2>
<p>Roku supports screen mirroring from many Android phones (Settings \u2192 System \u2192 Screen mirroring on the Roku). It works, but quality depends on your Wi-Fi and your phone stays busy while you watch.</p>

<h2>Option 3 (recommended): add a streaming stick</h2>
<p>For about the price of a month of cable, a <a href="/iptv-firestick/">Fire TV Stick 4K</a> or Google TV device plugged into your Roku TV's HDMI port gives you <a href="/tivimate/">TiviMate</a>, a proper TV guide and stable 4K. You switch inputs once and keep using Roku for everything else.</p>

<h2>Comparison</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Method</th><th>Quality</th><th>EPG / remote</th><th>Effort</th></tr></thead>
<tbody>
<tr><td>Roku Channel Store player</td><td>Unreliable</td><td>Limited</td><td>Low, but apps vanish</td></tr>
<tr><td>AirPlay from iPhone</td><td>Good</td><td>Use phone as remote</td><td>Low</td></tr>
<tr><td>Android screen mirroring</td><td>Variable</td><td>Phone only</td><td>Low</td></tr>
<tr><td>Fire TV / Google TV stick</td><td>Excellent, 4K</td><td>Full EPG, TV remote</td><td>One-time setup</td></tr>
</tbody></table></div>

<h2>What about Roku Express?</h2>
<p>Roku Express models are HD only and don't support AirPlay on all versions, so a separate stick is the best route.</p>
<p>Explore every option in our <a href="/iptv-devices/">IPTV devices hub</a>.</p>
""",
 faqs=[
  ("Can you watch IPTV on Roku?", "Only in limited ways. Roku doesn't allow sideloading and has few reliable IPTV players. AirPlay, screen mirroring or adding a Fire TV or Google TV stick are the practical options."),
  ("Is there an IPTV Smarters app on Roku?", "No official IPTV Smarters app is reliably available on Roku. Be cautious of channels using similar names."),
  ("Can I use TiviMate on Roku?", "No. TiviMate runs on Android only. Plug a Fire TV Stick or Google TV device into your Roku TV to use it."),
  ("What's the cheapest way to get IPTV on a Roku TV?", "AirPlay from an iPhone costs nothing extra. For the best experience, a Fire TV Stick 4K is an inexpensive one-time purchase."),
 ],
 related=["iptv-firestick", "iptv-apple-tv", "iptv-android-tv", "tivimate", "iptv-devices", "iptv-samsung-tv", "iptv-box", "iptv-free-trial"],
),

dict(
 slug="iptv-pc-mac", nav="PC & Mac", cluster="Device", parent=DEV, img="mclaren-f1", pos="center 60%",
 title="IPTV on PC & Mac: Best Players for Windows and macOS",
 desc="Watch IPTV on a Windows PC, Mac or laptop: the best players (IPTV Smarters, VLC, MyIPTV Player), how to add your M3U or Xtream login, and browser options.",
 h1="IPTV on PC and Mac: best players and setup",
 eyebrow="Windows, macOS & browser",
 lede="Your laptop or desktop is a perfectly good IPTV screen, whether it's for a second game while you work or a movie in bed.",
 answer="To watch IPTV on a PC or Mac, install a desktop player such as IPTV Smarters (Windows and macOS), VLC or MyIPTV Player (Windows), then add your Mojo4K Xtream login or M3U link. VLC is the quickest test: Media \u2192 Open Network Stream and paste the M3U URL. Browsers can't play most IPTV streams without a dedicated web player.",
 card="Desktop players for Windows and macOS, plus the quickest VLC test.",
 body="""
<h2>Best IPTV players for computers</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Player</th><th>Windows</th><th>macOS</th><th>Best for</th></tr></thead>
<tbody>
<tr><td><a href="/iptv-smarters-pro/">IPTV Smarters</a></td><td>Yes</td><td>Yes</td><td>Full experience with EPG, VOD and catch-up</td></tr>
<tr><td><a href="/vlc-iptv/">VLC media player</a></td><td>Yes</td><td>Yes</td><td>Quick testing, lightweight playback</td></tr>
<tr><td>MyIPTV Player</td><td>Yes (Microsoft Store)</td><td>No</td><td>Simple channel list with EPG</td></tr>
<tr><td><a href="/kodi-iptv/">Kodi</a></td><td>Yes</td><td>Yes</td><td>Home-theatre PCs, TV-style interface</td></tr>
<tr><td>iPlayTV / IPTVX</td><td>No</td><td>Yes (Apple silicon)</td><td>Native Mac apps</td></tr>
</tbody></table></div>

<h2>Quickest test: VLC</h2>
<ol class="howto">
<li>Install VLC from videolan.org.</li>
<li>Choose <strong>Media \u2192 Open Network Stream</strong> (Windows) or <strong>File \u2192 Open Network</strong> (Mac).</li>
<li>Paste your Mojo4K M3U URL and press Play.</li>
<li>Open the playlist view (Ctrl+L / Cmd+Shift+P) to browse channels.</li>
</ol>
<p>VLC is great for testing but has no proper TV guide. Our <a href="/vlc-iptv/">VLC IPTV guide</a> covers tips and limits.</p>

<h2>Full setup: IPTV Smarters on Windows or Mac</h2>
<ol class="howto">
<li>Download the desktop app from the official IPTV Smarters website.</li>
<li>Open it and choose <strong>Login with Xtream Codes API</strong>.</li>
<li>Enter any name, then your username, password and server URL.</li>
<li>Use Live TV, Movies, Series and the TV Guide just like on a TV.</li>
</ol>

<h2>Can I watch IPTV in Chrome or another browser?</h2>
<p>Browsers can't play raw IPTV stream formats (MPEG-TS) on their own, so pasting an M3U link into Chrome won't work. Some web players can, but they often need the stream in HLS (m3u8) format. A desktop app is more reliable.</p>

<h2>Tips for laptops</h2>
<ul>
<li>Plug into power: decoding 4K is demanding on battery.</li>
<li>Use a wired connection or stay close to the router.</li>
<li>Connect to your TV by HDMI to turn a laptop into an IPTV box in a pinch.</li>
</ul>
""",
 faqs=[
  ("What is the best IPTV player for Windows?", "IPTV Smarters for a full TV experience, MyIPTV Player for simplicity, and VLC for quick testing."),
  ("Can I watch IPTV on a Mac?", "Yes. IPTV Smarters, VLC and native Mac apps such as iPlayTV and IPTVX all work on macOS."),
  ("How do I play an M3U file on my PC?", "Open VLC, choose Media \u2192 Open Network Stream, paste the M3U URL and press Play. For a downloaded .m3u file, simply open it with VLC."),
  ("Can I watch IPTV in Google Chrome?", "Not directly. Chrome can't play most IPTV streams without a web player. Use a desktop app instead."),
 ],
 related=["vlc-iptv", "iptv-smarters-pro", "kodi-iptv", "iptv-m3u-playlist", "iptv-apple-tv", "iptv-devices", "iptv-apps", "iptv-free-trial"],
),

dict(
 slug="iptv-android-tv", nav="Android TV & Google TV", cluster="Device", parent=DEV, img="real-madrid-ucl", pos="center 40%",
 title="IPTV on Android TV, Google TV & Nvidia Shield (2026)",
 desc="Set up IPTV on Android TV and Google TV devices, Nvidia Shield, onn and Sony, TCL or Hisense TVs: best players, install steps and settings for smooth 4K.",
 h1="IPTV on Android TV, Google TV and Nvidia Shield",
 eyebrow="Android TV & Google TV",
 lede="Android TV is the best platform for IPTV: every major player is available, apps install from the Play Store and 4K playback is excellent.",
 answer="To watch IPTV on Android TV or Google TV, install TiviMate, IPTV Smarters Pro or IMPlayer from the Google Play Store, then add your Mojo4K Xtream login or M3U link. This works on Nvidia Shield, onn 4K boxes, Google TV Streamer, Formuler boxes and Sony, TCL, Hisense or Philips TVs running Google TV.",
 card="Play Store players and best settings for Android TV, Google TV and Shield.",
 body="""
<h2>Devices this guide covers</h2>
<ul>
<li><strong>Nvidia Shield TV and Shield TV Pro</strong>: the smoothest Android TV experience.</li>
<li><strong>Google TV Streamer</strong>: Google's current device (the Chromecast was discontinued in 2024, but existing Chromecast with Google TV units work the same way).</li>
<li><strong>onn 4K and 4K Pro (Walmart)</strong>, Xiaomi Mi Box and TV Stick.</li>
<li><strong>Smart TVs with Google TV</strong> from Sony, TCL, Hisense and Philips.</li>
<li><strong>Formuler</strong> boxes (see the dedicated <a href="/formuler-z11/">Formuler Z11 guide</a>).</li>
</ul>

<h2>Best players on Android TV</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>App</th><th>Why choose it</th></tr></thead>
<tbody>
<tr><td><a href="/tivimate/">TiviMate</a></td><td>Best TV-guide interface, multi-view, recording (Premium)</td></tr>
<tr><td><a href="/iptv-smarters-pro/">IPTV Smarters Pro</a></td><td>Simple, free, good VOD browsing</td></tr>
<tr><td><a href="/implayer/">IMPlayer</a></td><td>Modern design, syncs across devices</td></tr>
<tr><td><a href="/xciptv/">XCIPTV</a></td><td>Lightweight, good for low-memory devices</td></tr>
<tr><td>OTT Navigator</td><td>Highly configurable for power users</td></tr>
<tr><td><a href="/stbemu-pro/">STBEmu</a></td><td>For MAG portal logins</td></tr>
</tbody></table></div>

<h2>Setup in four steps</h2>
<ol class="howto">
<li>Open the <strong>Google Play Store</strong> on your device and install your chosen player.</li>
<li>Open the app and pick <strong>Add playlist</strong> \u2192 <strong>Xtream Codes login</strong> (or M3U).</li>
<li>Enter the server URL, username and password from your Mojo4K email.</li>
<li>Let channels and EPG load, then create favourite groups.</li>
</ol>

<h2>Best settings for 4K and sports</h2>
<ul>
<li><strong>Auto frame rate:</strong> in TiviMate, Settings \u2192 Playback \u2192 AFR. On Shield, also enable Settings \u2192 Display &amp; Sound \u2192 Advanced \u2192 Match content frame rate.</li>
<li><strong>Hardware decoding:</strong> leave on (default) for HEVC 4K.</li>
<li><strong>Buffer:</strong> Medium; raise to Large if your Wi-Fi is weak.</li>
<li><strong>Ethernet:</strong> Shield and many boxes have a port; use it for <a href="/4k-iptv/">4K</a>.</li>
</ul>

<h2>Phones and tablets</h2>
<p>The same apps run on Android phones and tablets, and many sync favourites with your TV. Chromecast-compatible players can cast to a Google TV device.</p>

<h2>Troubleshooting</h2>
<p>If a stream stutters, see our <a href="/iptv-buffering-fix/">buffering fix guide</a>. If the Play Store says an app isn't compatible, your device may be uncertified; consider a certified box from our <a href="/iptv-box/">IPTV box guide</a>.</p>
""",
 faqs=[
  ("What is the best IPTV app for Android TV?", "TiviMate is the favourite thanks to its TV-guide layout, multi-view and recording. IPTV Smarters Pro and IMPlayer are good free alternatives."),
  ("Is Nvidia Shield good for IPTV?", "Yes. Nvidia Shield remains one of the smoothest IPTV devices, with excellent 4K playback and frame-rate matching."),
  ("Does IPTV work on Chromecast with Google TV?", "Yes. Install a player from the Play Store. Google has replaced Chromecast with the Google TV Streamer, which works the same way."),
  ("Can I use IPTV on a Sony or TCL Google TV?", "Yes. Any TV running Google TV or Android TV can install IPTV players from the Play Store."),
 ],
 related=["tivimate", "iptv-box", "formuler-z11", "iptv-firestick", "implayer", "4k-iptv", "iptv-devices", "iptv-free-trial"],
),
]
