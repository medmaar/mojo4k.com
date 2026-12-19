# App hub + player app pages (protected class)
APP = "iptv-apps"
PAGES = [
dict(
 slug="iptv-apps", nav="IPTV apps", cluster="Apps hub", schema="CollectionPage", img="yellowstone", pos="center 35%",
 children=["tivimate", "iptv-smarters-pro", "implayer", "xciptv", "stbemu-pro", "smart-iptv", "flix-iptv", "vlc-iptv", "kodi-iptv", "plex-iptv"],
 title="Best IPTV Player Apps 2026: TiviMate, Smarters & More",
 desc="Compare the best IPTV player apps for 2026: TiviMate, IPTV Smarters Pro, IMPlayer, XCIPTV, STBEmu, Smart IPTV, Flix IPTV, VLC, Kodi and Plex, by device.",
 h1="Best IPTV player apps in 2026",
 eyebrow="Apps hub",
 lede="Your subscription supplies the channels; the player app decides how good it feels to watch them. Here's how the main IPTV players compare and which one suits your device.",
 answer="The best IPTV player depends on your device: TiviMate on Fire TV and Android TV, IMPlayer, iPlayTV or IPTVX on Apple TV and iPhone, IBO Player Pro, Smart IPTV or Flix IPTV on Samsung and LG TVs, and IPTV Smarters or VLC on computers. None of these apps include channels; you add a subscription such as Mojo4K.",
 card="Every major IPTV player compared, with the best choice for each device.",
 body="""
<h2>An IPTV player is not an IPTV service</h2>
<p>Apps like TiviMate and IPTV Smarters Pro are <strong>players</strong>, much like a web browser. They don't come with channels. You load a playlist or login from a provider into them. Be wary of anyone selling an \u201cIPTV Smarters subscription\u201d or \u201cTiviMate IPTV\u201d: they're selling a third-party service under the app's name. Mojo4K works with all of the players below.</p>

<h2>Comparison table</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>App</th><th>Platforms</th><th>Login types</th><th>Price</th><th>Best for</th></tr></thead>
<tbody>
<tr><td><a href="/tivimate/">TiviMate</a></td><td>Android TV, Fire TV, Android</td><td>Xtream, M3U</td><td>Free / Premium</td><td>Best TV-guide experience</td></tr>
<tr><td><a href="/iptv-smarters-pro/">IPTV Smarters Pro</a></td><td>Android, iOS, Fire TV, Windows, Mac</td><td>Xtream, M3U</td><td>Free</td><td>Works almost everywhere</td></tr>
<tr><td><a href="/implayer/">IMPlayer</a></td><td>Android TV, Fire TV, iOS, tvOS</td><td>Xtream, M3U</td><td>Free / Premium</td><td>Modern design, cross-device sync</td></tr>
<tr><td><a href="/xciptv/">XCIPTV</a></td><td>Android, Fire TV</td><td>Xtream, M3U</td><td>Free</td><td>Lightweight on older devices</td></tr>
<tr><td><a href="/stbemu-pro/">STBEmu</a></td><td>Android, Fire TV</td><td>MAG portal</td><td>Free / Pro</td><td>MAG-style portals without a MAG box</td></tr>
<tr><td><a href="/smart-iptv/">Smart IPTV</a></td><td>Samsung, LG, Android TV</td><td>M3U</td><td>One-time activation</td><td>Simple smart TV setup</td></tr>
<tr><td><a href="/flix-iptv/">Flix IPTV</a></td><td>Samsung, LG, Android</td><td>Xtream, M3U</td><td>Activation after trial</td><td>Customisable smart TV player</td></tr>
<tr><td>IBO Player Pro</td><td>Samsung, LG, Android, more</td><td>Xtream, M3U</td><td>Free 1 year with Mojo4K yearly plan</td><td>Polished smart TV player</td></tr>
<tr><td><a href="/vlc-iptv/">VLC</a></td><td>Windows, Mac, Linux, mobile</td><td>M3U</td><td>Free</td><td>Quick testing</td></tr>
<tr><td><a href="/kodi-iptv/">Kodi</a></td><td>Everywhere except Apple TV store</td><td>M3U + XMLTV</td><td>Free</td><td>Home-theatre setups</td></tr>
<tr><td><a href="/plex-iptv/">Plex / Jellyfin / Emby</a></td><td>Media servers</td><td>M3U via tuner</td><td>Varies</td><td>Combining IPTV with your media library</td></tr>
</tbody></table></div>

<h2>Best IPTV app by device</h2>
<ul>
<li><strong>Fire TV Stick:</strong> TiviMate (see <a href="/iptv-firestick/">Firestick setup</a>).</li>
<li><strong>Android TV / Google TV / Shield:</strong> TiviMate or IMPlayer (<a href="/iptv-android-tv/">guide</a>).</li>
<li><strong>Formuler:</strong> MyTVOnline 3 (<a href="/formuler-z11/">guide</a>).</li>
<li><strong>Samsung / LG:</strong> IBO Player Pro, Smart IPTV or Flix IPTV (<a href="/iptv-samsung-tv/">Samsung</a>, <a href="/iptv-lg-tv/">LG</a>).</li>
<li><strong>Apple TV / iPhone:</strong> iPlayTV, IPTVX or IMPlayer (<a href="/iptv-apple-tv/">guide</a>).</li>
<li><strong>Windows / Mac:</strong> IPTV Smarters or VLC (<a href="/iptv-pc-mac/">guide</a>).</li>
<li><strong>MAG-style portal on Android:</strong> STBEmu.</li>
</ul>

<h2>Only download from official sources</h2>
<p>Search results for IPTV apps are full of \u201cpremium unlocked\u201d downloads. Modified APKs are a common way malware reaches streaming devices. Install from the Play Store, App Store, Amazon Appstore, your TV's store or the developer's official website only.</p>

<h2>Xtream Codes vs M3U: which login should you use?</h2>
<p>Most players accept both. Xtream Codes logins load channels, VOD and EPG automatically and are easier to type on a TV; M3U links work in more apps. See <a href="/xtream-codes-iptv/">Xtream Codes explained</a> and <a href="/iptv-m3u-playlist/">M3U playlists explained</a>.</p>
""",
 faqs=[
  ("What is the best IPTV player?", "TiviMate is widely considered the best on Android TV and Fire TV. On Apple devices iPlayTV and IPTVX stand out, and on Samsung or LG TVs IBO Player Pro is a strong choice."),
  ("Do IPTV apps come with channels?", "No. IPTV player apps are empty until you add a playlist or login from an IPTV provider."),
  ("Is IPTV Smarters Pro free?", "Yes, the IPTV Smarters Pro player is free. It doesn't include any channels; you add your own subscription."),
  ("Which IPTV apps work with Mojo4K?", "All major players work, including TiviMate, IPTV Smarters Pro, IMPlayer, XCIPTV, IBO Player Pro, Smart IPTV, Flix IPTV, STBEmu, VLC and Kodi."),
 ],
 related=["tivimate", "iptv-smarters-pro", "implayer", "iptv-devices", "xtream-codes-iptv", "iptv-m3u-playlist", "iptv-firestick", "iptv-free-trial"],
),

dict(
 slug="tivimate", nav="TiviMate", cluster="App", parent=APP, img="hockey-canada", pos="center 30%",
 title="TiviMate IPTV Player: Setup, Premium & Firestick (2026)",
 desc="TiviMate guide for 2026: install on Firestick and Android TV, add your Xtream or M3U playlist, what TiviMate Premium unlocks, and the best settings.",
 h1="TiviMate IPTV Player: setup, Premium and best settings",
 eyebrow="TiviMate",
 lede="TiviMate is the IPTV player most enthusiasts end up using on Fire TV and Android TV. Here's how to install it, connect Mojo4K and decide whether Premium is worth it.",
 answer="TiviMate is an Android TV IPTV player with a cable-style TV guide. Install it from the Play Store on Android TV (or with Downloader on a Firestick), choose Add playlist, enter your Mojo4K Xtream Codes login or M3U link, and the channels and EPG load automatically. TiviMate Premium, bought through the TiviMate Companion app, adds multiple playlists, favourites, catch-up, recording and multi-view.",
 card="Install TiviMate on Firestick or Android TV and get the most from Premium.",
 body="""
<h2>What is TiviMate?</h2>
<p>TiviMate is a player app for Android TV, Google TV and Amazon Fire TV devices. It doesn't include channels; you connect your IPTV subscription. Its strength is the interface: a fast, cable-style grid guide that makes thousands of channels feel organised. It isn't available for Apple TV, iPhone, Samsung or LG TVs.</p>

<h2>TiviMate free vs TiviMate Premium</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Feature</th><th>Free</th><th>Premium</th></tr></thead>
<tbody>
<tr><td>Live TV and TV guide</td><td>Yes</td><td>Yes</td></tr>
<tr><td>Multiple playlists</td><td>One</td><td>Multiple</td></tr>
<tr><td>Favourites and custom groups</td><td>No</td><td>Yes</td></tr>
<tr><td>Catch-up</td><td>No</td><td>Yes</td></tr>
<tr><td>Recording and scheduled recording</td><td>No</td><td>Yes</td></tr>
<tr><td>Multi-view (several channels at once)</td><td>No</td><td>Yes</td></tr>
<tr><td>Devices per Premium account</td><td>\u2014</td><td>Up to 5</td></tr>
</tbody></table></div>
<p><strong>TiviMate Premium cost:</strong> Premium is sold as an annual subscription or a one-time lifetime licence through the TiviMate Companion app on an Android phone. Prices change and vary by region, so check the current price in the Companion app. Avoid sellers offering a \u201cTiviMate Premium account\u201d from unofficial sources.</p>

<h2>Install TiviMate</h2>
<h3>On Android TV, Google TV, Nvidia Shield or Formuler</h3>
<p>Open the Google Play Store, search for <strong>TiviMate IPTV Player</strong>, install. Details for every Android device: <a href="/iptv-android-tv/">IPTV on Android TV</a>.</p>
<h3>On Fire TV Stick (TiviMate for Firestick)</h3>
<ol class="howto">
<li>Enable <strong>Developer Options</strong> (Settings \u2192 My Fire TV \u2192 About \u2192 click the device name 7 times).</li>
<li>Install <strong>Downloader</strong> from the Amazon Appstore and allow it to install unknown apps.</li>
<li>In Downloader, enter TiviMate's official download address and install.</li>
</ol>
<p>Full walkthrough with screenshots of each menu: <a href="/iptv-firestick/">IPTV on Firestick</a>. On Vega OS models such as the Fire TV Stick 4K Select, TiviMate can't be installed.</p>

<h2>Add your Mojo4K playlist to TiviMate</h2>
<ol class="howto">
<li>Open TiviMate and choose <strong>Add playlist</strong>.</li>
<li>Select <strong>Xtream Codes login</strong> (recommended) or <strong>M3U playlist</strong>.</li>
<li>Enter the server address, username and password from your email (or paste the M3U URL).</li>
<li>Press <strong>Next</strong>. TiviMate shows the channel, movie and series counts; press <strong>Done</strong>.</li>
<li>The EPG loads automatically with Xtream logins. For M3U, add the EPG URL we provide under Settings \u2192 EPG.</li>
</ol>

<h2>Best TiviMate settings</h2>
<ul>
<li><strong>Playback \u2192 Buffer size:</strong> Medium (Large on weak Wi-Fi).</li>
<li><strong>Playback \u2192 AFR (auto frame rate):</strong> On, for smoother sports on Android TV.</li>
<li><strong>EPG \u2192 Update on app start:</strong> On; set the time offset if your guide is out by an hour.</li>
<li><strong>Appearance \u2192 Hide channel groups</strong> you never watch to speed up browsing.</li>
<li><strong>Remote control \u2192 Channel up/down</strong> mapping for zapping like cable.</li>
</ul>

<h2>TiviMate on other devices</h2>
<ul>
<li><strong>TiviMate on Apple TV / iPhone:</strong> not available. The iPhone Companion app manages Premium only. Use iPlayTV or <a href="/implayer/">IMPlayer</a> instead (<a href="/iptv-apple-tv/">Apple guide</a>).</li>
<li><strong>TiviMate on Samsung / LG:</strong> not available. Use IBO Player Pro (<a href="/iptv-samsung-tv/">Samsung</a>, <a href="/iptv-lg-tv/">LG</a>) or plug in a Fire TV Stick.</li>
<li><strong>TiviMate on Roku:</strong> not available; see <a href="/iptv-roku/">IPTV on Roku</a>.</li>
<li><strong>TiviMate on PC or Mac:</strong> not available natively; use <a href="/iptv-pc-mac/">a desktop player</a>.</li>
</ul>

<h2>TiviMate troubleshooting</h2>
<p><strong>\u201cNo channels\u201d after adding a playlist:</strong> check for typos in the server URL (including the port). <strong>Guide is empty:</strong> Settings \u2192 EPG \u2192 Update EPG. <strong>Buffering:</strong> raise the buffer and work through our <a href="/iptv-buffering-fix/">buffering checklist</a>.</p>

<h2>TiviMate vs IPTV Smarters Pro</h2>
<p>TiviMate wins on the live-TV guide and recording; <a href="/iptv-smarters-pro/">IPTV Smarters Pro</a> is free and runs on more platforms. Many Mojo4K customers use TiviMate on the living-room TV and Smarters on phones.</p>
{{cta}}
""",
 faqs=[
  ("Is TiviMate free?", "TiviMate has a free version with basic live TV and guide features. Premium unlocks multiple playlists, favourites, catch-up, recording and multi-view."),
  ("How much is TiviMate Premium?", "TiviMate Premium is sold as an annual subscription or a lifetime licence through the TiviMate Companion app. Check the app for the current price in your region."),
  ("Does TiviMate come with channels?", "No. TiviMate is a player only. You add channels by entering an IPTV subscription such as Mojo4K."),
  ("Can I use TiviMate on a Firestick?", "Yes, on Fire OS models such as the Fire TV Stick 4K and 4K Max. Install it with the Downloader app."),
  ("Is TiviMate available on Apple TV or Roku?", "No. TiviMate is only available for Android-based devices including Android TV, Google TV and Fire TV."),
  ("How many devices can use one TiviMate Premium account?", "One TiviMate Premium account can be activated on up to five devices."),
 ],
 related=["iptv-firestick", "iptv-android-tv", "iptv-smarters-pro", "implayer", "xtream-codes-iptv", "iptv-buffering-fix", "iptv-apps", "iptv-free-trial"],
),

dict(
 slug="iptv-smarters-pro", nav="IPTV Smarters Pro", cluster="App", parent=APP, img="brooklyn-nets", pos="center",
 title="IPTV Smarters Pro: Setup on Firestick, TV, PC & iPhone",
 desc="IPTV Smarters Pro guide: download it safely, log in with Xtream Codes or M3U on Firestick, Android, iPhone (Smarters Player Lite), Windows and Mac, and fix errors.",
 h1="IPTV Smarters Pro: setup on every device",
 eyebrow="IPTV Smarters Pro",
 lede="IPTV Smarters Pro is the most widely used IPTV player in the world, mostly because it runs almost everywhere. Here's how to set it up with Mojo4K on each device.",
 answer="IPTV Smarters Pro is a free IPTV player for Android, Fire TV, iOS (as Smarters Player Lite), Windows and macOS. Install it from your device's app store or the official Smarters website, choose \u201cLogin with Xtream Codes API\u201d, and enter the username, password and server URL from your Mojo4K email. The app has no channels of its own.",
 card="Install and log in to IPTV Smarters Pro on Firestick, phone, TV or computer.",
 body="""
<h2>What is IPTV Smarters Pro?</h2>
<p>IPTV Smarters Pro is a player app made by WHMCS Smarters. It organises live TV, movies, series and catch-up from your provider into a simple tile interface. It's often misspelled (\u201cIPTV Smasters\u201d, \u201cIP TV Smarter Pro\u201d) and often confused with a service. <strong>IPTV Smarters doesn't sell channels</strong>: any \u201cIPTV Smarters subscription\u201d is a third-party service using the name.</p>

<h2>Where IPTV Smarters Pro is available</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Platform</th><th>How to get it</th></tr></thead>
<tbody>
<tr><td>Android phones and tablets, Android TV</td><td>Google Play Store</td></tr>
<tr><td>Fire TV Stick</td><td>Amazon Appstore where listed, otherwise Downloader from the official site</td></tr>
<tr><td>iPhone, iPad, Apple TV</td><td>App Store, listed as <strong>Smarters Player Lite</strong></td></tr>
<tr><td>Windows and macOS</td><td>Desktop app from the official website</td></tr>
<tr><td>Samsung and LG TVs</td><td>Availability has varied; use IBO Player Pro if missing</td></tr>
<tr><td>Roku</td><td>Not available</td></tr>
</tbody></table></div>

<h2>Log in with Xtream Codes (recommended)</h2>
<ol class="howto">
<li>Open IPTV Smarters Pro and accept the terms.</li>
<li>Choose <strong>Login with Xtream Codes API</strong>.</li>
<li>Enter any name (\u201cMojo4K\u201d), then your <strong>username</strong>, <strong>password</strong> and <strong>URL</strong> (including <code>http://</code> and the port).</li>
<li>Tap <strong>Add user</strong>. Live TV, movies, series and the guide download automatically.</li>
</ol>
<p>Prefer a playlist link? Choose <strong>Load your playlist or file/URL</strong> and paste the M3U URL. More on the difference: <a href="/xtream-codes-iptv/">Xtream Codes vs M3U</a>.</p>

<h2>IPTV Smarters Pro on Firestick</h2>
<p>If it isn't in your Amazon Appstore, enable Developer Options and install it with Downloader using the official Smarters download link. Step-by-step: <a href="/iptv-firestick/">IPTV on Firestick</a>.</p>

<h2>IPTV Smarters on iPhone and Apple TV</h2>
<p>Search the App Store for <strong>Smarters Player Lite</strong>. The login steps are the same. Other strong Apple players are covered in our <a href="/iptv-apple-tv/">Apple TV and iPhone guide</a>.</p>

<h2>IPTV Smarters Pro on PC and Mac</h2>
<p>Download the desktop version from the official website. Windows may show a SmartScreen warning for new versions; choose \u201cMore info \u2192 Run anyway\u201d only if you downloaded from the official site. See <a href="/iptv-pc-mac/">IPTV on PC and Mac</a>.</p>

<h2>Useful settings</h2>
<ul>
<li><strong>Settings \u2192 Player selection:</strong> try the alternative player if a channel won't play.</li>
<li><strong>Settings \u2192 Time format / EPG time shift:</strong> fix a guide that's off by an hour.</li>
<li><strong>Settings \u2192 Stream format:</strong> switch between MPEG-TS and HLS if you see errors.</li>
<li><strong>Parental control:</strong> lock adult or unwanted categories with a PIN.</li>
</ul>

<h2>Common IPTV Smarters errors</h2>
<h3>\u201cInvalid username or password\u201d</h3>
<p>Check for spaces copied with the password and make sure the URL includes the port.</p>
<h3>Not working on Samsung TV</h3>
<p>The Samsung version has been removed and reinstated over time. Use IBO Player Pro or Flix IPTV (<a href="/iptv-samsung-tv/">Samsung guide</a>).</p>
<h3>Buffering</h3>
<p>Change player, then follow the <a href="/iptv-buffering-fix/">buffering fix guide</a>.</p>

<h2>IPTV Smarters Pro vs TiviMate</h2>
<p>Smarters is free and cross-platform; <a href="/tivimate/">TiviMate</a> has the better live-TV guide on Android TV. Using both is common.</p>
""",
 faqs=[
  ("Is IPTV Smarters Pro free?", "Yes. The app is free to download. It doesn't include channels; you log in with an IPTV subscription."),
  ("Is IPTV Smarters Pro a subscription service?", "No. It's only a player. Anyone selling an \u201cIPTV Smarters subscription\u201d is selling a third-party service."),
  ("How do I log in to IPTV Smarters Pro?", "Choose Login with Xtream Codes API and enter the username, password and server URL from your provider, or load an M3U URL."),
  ("Is IPTV Smarters Pro available on iPhone?", "Yes, as Smarters Player Lite on the App Store for iPhone, iPad and Apple TV."),
  ("Can I use IPTV Smarters Pro on a PC?", "Yes. Download the Windows or macOS desktop version from the official IPTV Smarters website."),
  ("Why is IPTV Smarters Pro not working on my Samsung TV?", "The Samsung app's availability has changed over time. Use IBO Player Pro or Flix IPTV on Samsung instead."),
 ],
 related=["tivimate", "iptv-firestick", "iptv-pc-mac", "iptv-apple-tv", "xtream-codes-iptv", "iptv-samsung-tv", "iptv-apps", "iptv-free-trial"],
),

dict(
 slug="implayer", nav="IMPlayer", cluster="App", parent=APP, img="scarface", pos="center 30%",
 title="IMPlayer IPTV: Setup on Android TV, Firestick & Apple TV",
 desc="IMPlayer guide: install the IPTV player on Android TV, Fire TV, iPhone and Apple TV, add your Xtream or M3U login, and what IMPlayer Premium adds.",
 h1="IMPlayer: modern IPTV player for TV and Apple devices",
 eyebrow="IMPlayer",
 lede="IMPlayer has become a popular TiviMate alternative thanks to its clean design and the fact that it runs on both Android and Apple devices.",
 answer="IMPlayer is an IPTV player for Android TV, Fire TV, Android phones, iPhone, iPad and Apple TV. Install it from your app store, choose to add a playlist, then enter your Mojo4K Xtream Codes login or M3U URL. IMPlayer Premium unlocks extras such as multiple playlists and syncing your setup across devices.",
 card="Set up IMPlayer on Android TV, Firestick, iPhone and Apple TV.",
 body="""
<h2>Why choose IMPlayer?</h2>
<ul>
<li><strong>Cross-platform:</strong> the same interface on Android TV and Apple TV, which TiviMate can't offer.</li>
<li><strong>Modern design</strong> with a grid TV guide and Netflix-style VOD browsing.</li>
<li><strong>Sync:</strong> with an account, playlists and favourites follow you between devices.</li>
<li><strong>Xtream Codes and M3U</strong> support, plus external EPG.</li>
</ul>

<h2>Install IMPlayer</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Device</th><th>Where</th></tr></thead>
<tbody>
<tr><td>Android TV / Google TV / Shield</td><td>Google Play Store</td></tr>
<tr><td>Fire TV Stick</td><td>Amazon Appstore if listed, or Downloader from the official site (<a href="/iptv-firestick/">how</a>)</td></tr>
<tr><td>iPhone, iPad, Apple TV</td><td>App Store (<a href="/iptv-apple-tv/">Apple guide</a>)</td></tr>
</tbody></table></div>
<p>IMPlayer has also appeared on some smart TV platforms; availability depends on your TV and region.</p>

<h2>Add your Mojo4K login</h2>
<ol class="howto">
<li>Open IMPlayer and choose <strong>Add playlist</strong>.</li>
<li>Select <strong>Xtream Codes</strong> and enter the server URL, username and password, or select <strong>M3U URL</strong> and paste your link.</li>
<li>Name it \u201cMojo4K\u201d and save. Channels, VOD and EPG load in a few seconds.</li>
</ol>

<h2>IMPlayer free vs Premium</h2>
<p>The free version handles everyday viewing. IMPlayer Premium (\u201cIMPlayer premium\u201d in the app) adds features such as multiple playlists, cloud sync and extra customisation. Check the in-app store for the current price and feature list, as it changes between versions.</p>

<h2>Recommended settings</h2>
<ul>
<li>Enable hardware decoding for <a href="/4k-iptv/">4K HEVC</a> channels.</li>
<li>Set the EPG time shift to your province's time zone.</li>
<li>Hide unused categories to keep the guide fast.</li>
</ul>

<h2>IMPlayer vs TiviMate vs Smarters</h2>
<p>On Android TV, <a href="/tivimate/">TiviMate</a> still has the deepest live-TV features. IMPlayer is the best choice if your household mixes Android and Apple devices, and <a href="/iptv-smarters-pro/">IPTV Smarters Pro</a> is the free fallback everywhere. Full comparison: <a href="/iptv-apps/">best IPTV apps</a>.</p>
""",
 faqs=[
  ("Is IMPlayer free?", "IMPlayer has a free version. IMPlayer Premium adds features like multiple playlists and cross-device sync."),
  ("Does IMPlayer work on Apple TV?", "Yes. IMPlayer is available on the App Store for Apple TV, iPhone and iPad."),
  ("Can I install IMPlayer on a Firestick?", "Yes. Install it from the Amazon Appstore if it's listed, or with Downloader from the official site."),
  ("Does IMPlayer include channels?", "No. IMPlayer is a player. You add your Mojo4K Xtream Codes login or M3U link."),
 ],
 related=["tivimate", "iptv-smarters-pro", "iptv-apple-tv", "iptv-android-tv", "iptv-firestick", "iptv-apps", "xtream-codes-iptv", "iptv-free-trial"],
),

dict(
 slug="xciptv", nav="XCIPTV", cluster="App", parent=APP, img="ufc-ringside", pos="80% center",
 title="XCIPTV Player: Setup on Firestick & Android (2026)",
 desc="XCIPTV player guide: install on Firestick and Android TV, log in with Xtream Codes, best settings for older devices, and how XCIPTV compares to TiviMate.",
 h1="XCIPTV player: lightweight IPTV for Firestick and Android",
 eyebrow="XCIPTV",
 lede="XCIPTV is a light, fast Xtream Codes player that runs well on older Fire TV Sticks and budget Android boxes where heavier apps struggle.",
 answer="XCIPTV is a free IPTV player for Android devices and Fire TV built around Xtream Codes logins. Install it from the Play Store or with Downloader on a Firestick, open it, enter your Mojo4K username, password and server URL, and it loads live TV, VOD, series and the EPG. It's a good choice for low-memory devices.",
 card="A lightweight Xtream Codes player for older Firesticks and Android boxes.",
 body="""
<h2>What is XCIPTV?</h2>
<p>XCIPTV (sometimes written \u201cXC IPTV\u201d) is an Android IPTV player designed for the <a href="/xtream-codes-iptv/">Xtream Codes</a> login format. Its main appeal is speed: it uses less memory than richer players, so channel lists and the guide stay responsive on older hardware.</p>

<h2>Install XCIPTV</h2>
<ul>
<li><strong>Android TV / phones:</strong> search the Google Play Store for XCIPTV.</li>
<li><strong>Fire TV Stick:</strong> enable Developer Options and install via Downloader from the official site. Our <a href="/iptv-firestick/">Firestick guide</a> shows every step.</li>
</ul>

<h2>Log in with Mojo4K</h2>
<ol class="howto">
<li>Open XCIPTV. On the login screen choose <strong>Xtream Codes</strong>.</li>
<li>Enter your <strong>username</strong>, <strong>password</strong> and <strong>server URL</strong> (with <code>http://</code> and port).</li>
<li>Press <strong>Sign in</strong>. Live TV, movies, series and EPG load automatically.</li>
</ol>

<h2>Best settings</h2>
<ul>
<li><strong>Settings \u2192 Player:</strong> switch between ExoPlayer and VLC engines if a channel won't play.</li>
<li><strong>Settings \u2192 Buffer:</strong> increase on weak Wi-Fi.</li>
<li><strong>Settings \u2192 EPG:</strong> set the time offset for your time zone.</li>
</ul>

<h2>XCIPTV vs TiviMate</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th></th><th>XCIPTV</th><th>TiviMate</th></tr></thead>
<tbody>
<tr><td>Cost</td><td>Free</td><td>Free / Premium</td></tr>
<tr><td>Performance on older devices</td><td>Very good</td><td>Good</td></tr>
<tr><td>TV guide</td><td>Basic grid</td><td>Best in class</td></tr>
<tr><td>Recording / multi-view</td><td>Limited</td><td>Yes (Premium)</td></tr>
</tbody></table></div>
<p>If your device can handle it, <a href="/tivimate/">TiviMate</a> offers more. If it can't, XCIPTV keeps things smooth. See all options in <a href="/iptv-apps/">best IPTV apps</a>.</p>
""",
 faqs=[
  ("What is XCIPTV?", "XCIPTV is a free Android and Fire TV IPTV player designed for Xtream Codes logins, known for being lightweight."),
  ("How do I use XCIPTV on Firestick?", "Enable Developer Options, install Downloader, download XCIPTV from its official site, then log in with your Xtream Codes details."),
  ("Does XCIPTV come with channels?", "No. It's a player only. You need an IPTV subscription such as Mojo4K."),
  ("Is XCIPTV better than TiviMate?", "TiviMate has more features and a better guide. XCIPTV is lighter and can run better on older or low-memory devices."),
 ],
 related=["tivimate", "iptv-firestick", "xtream-codes-iptv", "iptv-smarters-pro", "iptv-android-tv", "iptv-apps", "iptv-buffering-fix", "iptv-free-trial"],
),

dict(
 slug="stbemu-pro", nav="STBEmu Pro", cluster="App", parent=APP, img="nhl-composite", pos="center 30%",
 title="STBEmu Pro Setup: MAG Portal on Android & Firestick",
 desc="Set up STBEmu or STBEmu Pro on Android TV or Firestick: add your MAG portal URL, set the MAC address, choose a 4K profile and fix common STBEmu errors.",
 h1="STBEmu Pro: MAG portal IPTV on Android and Firestick",
 eyebrow="STBEmu",
 lede="STBEmu turns an Android device into a virtual MAG box, so you can use a portal-style login and interface without buying MAG hardware.",
 answer="To set up STBEmu Pro, open the app, go to Settings \u2192 Profiles \u2192 Test portal \u2192 Portal settings, enter the Mojo4K portal URL, then under STB configuration note or set the MAC address and send it to us so we can register it. Restart the portal and the MAG-style interface loads. Choose a 1920\u00d71080 or 4K screen resolution in the profile.",
 card="Use a MAG portal login on Android TV or Firestick with STBEmu.",
 body="""
<h2>What is STBEmu?</h2>
<p>STBEmu is an Android app that emulates an Infomir MAG set-top box. Providers that offer MAG portals (also called Stalker portals) can then work on a Fire TV Stick, Android TV box or phone. <strong>STBEmu Pro</strong> is the paid version without ads; the free version works the same way.</p>

<h2>Install STBEmu</h2>
<ul>
<li><strong>Android TV / Google TV:</strong> Google Play Store.</li>
<li><strong>Fire TV Stick:</strong> install with Downloader from the official source (see <a href="/iptv-firestick/">Firestick setup</a>).</li>
</ul>

<h2>Configure the portal</h2>
<ol class="howto">
<li>Open STBEmu. Press the menu button (or swipe from the left) and choose <strong>Settings</strong>.</li>
<li>Go to <strong>Profiles</strong> and select the default profile (or add a new one called \u201cMojo4K\u201d).</li>
<li>Open <strong>Portal settings \u2192 Portal URL</strong> and enter the address from your email.</li>
<li>Open <strong>STB configuration</strong>. Set <strong>STB model</strong> to MAG 250 or the model we specify, and note the <strong>MAC address</strong>.</li>
<li>Send us the MAC address so we can link it to your subscription.</li>
<li>Under <strong>Screen resolution</strong> choose 1920\u00d71080 (or 3840\u00d72160 on 4K devices).</li>
<li>Go back to the main screen and choose <strong>Reload portal</strong>.</li>
</ol>

<h2>STBEmu 4K</h2>
<p>There's no separate \u201cSTBEmu 4K\u201d app. 4K depends on the profile's screen resolution, your device's HEVC support and the channel. A Fire TV Stick 4K Max or Shield works well; see <a href="/4k-iptv/">4K IPTV requirements</a>.</p>

<h2>Common errors</h2>
<h3>\u201cSTB blocked\u201d / \u201cMAC not found\u201d</h3>
<p>The MAC in STB configuration doesn't match the one registered to your account. Copy it again carefully.</p>
<h3>Remote buttons do nothing</h3>
<p>In Settings \u2192 Keyboard and remote, map the Fire TV remote's buttons (especially Menu and Back).</p>
<h3>Buffering</h3>
<p>See <a href="/iptv-buffering-fix/">IPTV buffering fix</a>.</p>

<h2>STBEmu vs a real MAG box vs Xtream apps</h2>
<p>A <a href="/mag-box-iptv/">MAG box</a> gives the same interface on dedicated hardware. If you don't specifically want the portal look, an Xtream Codes player like <a href="/tivimate/">TiviMate</a> usually offers a better guide and more features.</p>
""",
 faqs=[
  ("What is STBEmu Pro?", "STBEmu Pro is the paid, ad-free version of STBEmu, an Android app that emulates a MAG set-top box so you can use portal-based IPTV logins."),
  ("How do I add a portal to STBEmu?", "Go to Settings \u2192 Profiles \u2192 your profile \u2192 Portal settings, enter the portal URL, then reload the portal. Your MAC address must be registered with your provider."),
  ("Does STBEmu work on Firestick?", "Yes, on Fire OS devices. Install it with the Downloader app and map the remote buttons in settings."),
  ("Is there an STBEmu 4K version?", "No separate app. Set the profile's screen resolution to 4K and use a 4K HEVC-capable device."),
 ],
 related=["mag-box-iptv", "iptv-firestick", "iptv-android-tv", "tivimate", "formuler-z11", "iptv-apps", "iptv-buffering-fix", "iptv-free-trial"],
),

dict(
 slug="smart-iptv", nav="Smart IPTV (SIPTV)", cluster="App", parent=APP, img="family-feud", pos="center 30%",
 title="Smart IPTV (SIPTV) Setup: Upload Your Playlist (2026)",
 desc="Set up Smart IPTV (SIPTV) on Samsung, LG or Android TV: find the MAC, upload your M3U playlist on the My List page, activate the app, plus SmartOne IPTV.",
 h1="Smart IPTV (SIPTV): setup and playlist upload",
 eyebrow="Smart IPTV",
 lede="Smart IPTV is one of the longest-running smart TV IPTV players. You don't type your playlist on the TV; you upload it from your phone using the TV's MAC address.",
 answer="To use Smart IPTV, install the app on your Samsung, LG or Android TV, note the MAC address shown on screen, open the official Smart IPTV \u201cMy List\u201d page on your phone or computer, enter the MAC and your Mojo4K M3U URL, then restart the app. After a trial period the app needs a small one-time activation fee per TV.",
 card="Upload your playlist to Smart IPTV and SmartOne IPTV using the TV's MAC.",
 body="""
<h2>What is Smart IPTV?</h2>
<p>Smart IPTV (often written SIPTV or \u201cmy siptv\u201d) is a simple IPTV player for smart TVs. It plays M3U playlists and shows a basic guide. It doesn't include channels, and it is unrelated to any IPTV service using \u201csmart\u201d in its name.</p>

<h2>Supported devices</h2>
<p>Samsung Tizen and LG webOS TVs, Android TV devices and some other platforms, depending on region. See also <a href="/iptv-samsung-tv/">IPTV on Samsung</a> and <a href="/iptv-lg-tv/">IPTV on LG</a>.</p>

<h2>Upload your Mojo4K playlist</h2>
<ol class="howto">
<li>Install <strong>Smart IPTV</strong> from your TV's app store and open it. Note the <strong>MAC address</strong> displayed.</li>
<li>On your phone or computer, go to the official Smart IPTV website and open the <strong>My List</strong> (playlist upload) page.</li>
<li>Enter the TV's MAC address.</li>
<li>Paste your Mojo4K <strong>M3U URL</strong> in the link field and choose to keep the playlist online (so channel updates apply automatically).</li>
<li>Submit, then restart Smart IPTV on the TV.</li>
</ol>
<p>Need your M3U link explained? See <a href="/iptv-m3u-playlist/">M3U playlists</a>.</p>

<h2>Activation</h2>
<p>Smart IPTV offers a free trial period, after which a one-time activation fee per TV is paid to the app developer on their website. That fee is for the app only; your channel subscription is separate.</p>

<h2>SmartOne IPTV</h2>
<p>SmartOne IPTV works in a similar MAC-based way: install the app, note its MAC, then add (\u201cgenerate\u201d) your playlist on the SmartOne website. The same Mojo4K M3U link works.</p>

<h2>Smart IPTV limitations</h2>
<ul>
<li>M3U only; no Xtream Codes login, so VOD categories are less organised.</li>
<li>Basic guide compared with <a href="/tivimate/">TiviMate</a> or IBO Player Pro.</li>
<li>Editing the playlist means re-uploading from the website.</li>
</ul>
<p>Want a richer smart TV player? Try IBO Player Pro (free for a year with the Mojo4K yearly plan) or <a href="/flix-iptv/">Flix IPTV</a>.</p>
""",
 faqs=[
  ("How do I add a playlist to Smart IPTV?", "Note the MAC address in the app, then upload your M3U URL on the official Smart IPTV My List page using that MAC, and restart the app."),
  ("Is Smart IPTV free?", "It has a trial period. After that a one-time activation fee per TV is paid to the app's developer."),
  ("Does Smart IPTV support Xtream Codes?", "No. Smart IPTV uses M3U playlists. For Xtream logins on a smart TV, use IBO Player Pro or Flix IPTV."),
  ("What is SmartOne IPTV?", "SmartOne IPTV is a similar smart TV player where you add your playlist on its website using the TV's MAC address."),
 ],
 related=["flix-iptv", "iptv-samsung-tv", "iptv-lg-tv", "iptv-m3u-playlist", "iptv-apps", "iptv-smarters-pro", "tivimate", "iptv-free-trial"],
),

dict(
 slug="flix-iptv", nav="Flix IPTV", cluster="App", parent=APP, img="yellowstone", pos="center 35%",
 title="Flix IPTV Player: Setup on Samsung, LG & Android",
 desc="Flix IPTV player setup: install on Samsung, LG or Android, add your Xtream or M3U playlist with the MAC address, activation, and best settings.",
 h1="Flix IPTV: setup on smart TVs and Android",
 eyebrow="Flix IPTV",
 lede="Flix IPTV is a customisable player that's popular on Samsung and LG TVs, with themes, subtitles support and both M3U and Xtream logins.",
 answer="To set up Flix IPTV, install it from your TV's app store, open it and note the MAC address, then go to the official Flix IPTV website's playlist upload page, enter the MAC and your Mojo4K M3U link or Xtream details, and restart the app. Flix IPTV has a free trial, then a one-time activation fee per device.",
 card="Add your playlist to Flix IPTV on Samsung, LG and Android.",
 body="""
<h2>What is Flix IPTV?</h2>
<p>Flix IPTV is a player app, not a channel service. It runs on Samsung Tizen and LG webOS TVs, Android devices and more, and stands out for its custom themes, multi-language subtitles and tidy VOD layout.</p>

<h2>Setup</h2>
<ol class="howto">
<li>Install <strong>Flix IPTV</strong> from the Samsung Apps or LG Content Store (or Play Store on Android).</li>
<li>Open it; the <strong>MAC address</strong> is shown on the start screen (or under Settings \u2192 User account).</li>
<li>On your phone or computer, open the official Flix IPTV website and go to the playlist upload page.</li>
<li>Enter the MAC, then your Mojo4K <strong>M3U URL</strong> or <strong>Xtream</strong> server, username and password.</li>
<li>Restart Flix IPTV on the TV to load your channels and EPG.</li>
</ol>

<h2>Activation</h2>
<p>After a trial period, Flix IPTV requires a one-time activation per device, paid to the developer on their website. Your Mojo4K subscription is separate.</p>

<h2>Useful settings</h2>
<ul>
<li><strong>Settings \u2192 Themes:</strong> pick a layout you find easy to read from the sofa.</li>
<li><strong>Settings \u2192 Change player:</strong> try the alternative player if a channel won't start.</li>
<li><strong>Settings \u2192 Time format and EPG offset</strong> for your time zone.</li>
<li><strong>Parental control</strong> for categories you want to lock.</li>
</ul>

<h2>Flix IPTV vs other smart TV players</h2>
<p>Compared with <a href="/smart-iptv/">Smart IPTV</a>, Flix supports Xtream logins and has richer VOD browsing. Compared with IBO Player Pro, it's similar in features; IBO is free for a year with our annual plan. More choices: <a href="/iptv-apps/">best IPTV apps</a>, <a href="/iptv-samsung-tv/">Samsung guide</a>, <a href="/iptv-lg-tv/">LG guide</a>.</p>
""",
 faqs=[
  ("Is Flix IPTV free?", "Flix IPTV has a free trial, then requires a one-time activation fee per device paid to the developer."),
  ("Does Flix IPTV include channels?", "No. It's a player. You add your Mojo4K M3U link or Xtream login."),
  ("Is Flix IPTV available on Samsung and LG?", "Yes, Flix IPTV is available on Samsung Tizen and LG webOS TVs in most regions, as well as Android."),
  ("How do I find the MAC address in Flix IPTV?", "It's displayed when the app opens, and under the user account section of settings."),
 ],
 related=["smart-iptv", "iptv-samsung-tv", "iptv-lg-tv", "iptv-apps", "iptv-m3u-playlist", "xtream-codes-iptv", "iptv-smarters-pro", "iptv-free-trial"],
),

dict(
 slug="vlc-iptv", nav="VLC IPTV", cluster="App", parent=APP, img="mclaren-f1", pos="center 60%",
 title="IPTV on VLC: Play an M3U Playlist in VLC Media Player",
 desc="How to watch IPTV in VLC media player on Windows, Mac, Android and iPhone: open your M3U link, browse channels, add EPG workarounds and fix VLC stream errors.",
 h1="IPTV on VLC: play your M3U playlist in seconds",
 eyebrow="VLC media player",
 lede="VLC is the fastest way to test an IPTV playlist on almost any device. It's free, open source and already installed on many computers.",
 answer="To watch IPTV in VLC, open VLC media player, choose Media \u2192 Open Network Stream (File \u2192 Open Network on Mac), paste your Mojo4K M3U URL and press Play. Open the playlist view to browse channels. VLC is ideal for testing but doesn't show a TV guide, so use a dedicated player for everyday viewing.",
 card="Open your M3U link in VLC on any computer or phone.",
 body="""
<h2>Watch IPTV in VLC on Windows</h2>
<ol class="howto">
<li>Install VLC from the official VideoLAN website.</li>
<li>Open VLC and choose <strong>Media \u2192 Open Network Stream</strong> (Ctrl+N).</li>
<li>Paste your Mojo4K M3U URL and click <strong>Play</strong>.</li>
<li>Press <strong>Ctrl+L</strong> to open the playlist and double-click any channel.</li>
</ol>

<h2>Watch IPTV in VLC on Mac</h2>
<ol class="howto">
<li>Open VLC and choose <strong>File \u2192 Open Network</strong> (Cmd+N).</li>
<li>Paste the M3U URL and click <strong>Open</strong>.</li>
<li>Show the playlist with <strong>Window \u2192 Playlist</strong>.</li>
</ol>

<h2>VLC on Android and iPhone</h2>
<p>In VLC for Android or iOS, open the menu and choose <strong>Stream</strong> (or Network \u2192 Open network stream), then paste the URL. It's handy for a quick check but awkward with large channel lists.</p>

<h2>What VLC can't do well</h2>
<ul>
<li><strong>No TV guide:</strong> VLC doesn't display XMLTV EPG data.</li>
<li><strong>Large playlists load slowly</strong> and are hard to browse.</li>
<li><strong>No catch-up or VOD categories.</strong></li>
</ul>
<p>For daily use on a computer, try IPTV Smarters or MyIPTV Player (<a href="/iptv-pc-mac/">PC and Mac guide</a>). On a TV, see <a href="/tivimate/">TiviMate</a> or our <a href="/iptv-apps/">apps hub</a>.</p>

<h2>Fixing VLC stream errors</h2>
<h3>\u201cYour input can't be opened\u201d</h3>
<p>Check the URL is complete (it's long; copy it in one go) and your subscription is active.</p>
<h3>Stuttering playback</h3>
<p>Go to <strong>Tools \u2192 Preferences \u2192 Show settings: All \u2192 Input/Codecs</strong> and raise <strong>Network caching</strong> to 3000 ms. More fixes in <a href="/iptv-buffering-fix/">IPTV buffering fix</a>.</p>
<h3>Picture but no sound</h3>
<p>Under Audio \u2192 Audio track, choose a different track; some channels carry several languages.</p>
<p>New to M3U? Read <a href="/iptv-m3u-playlist/">M3U playlists explained</a>.</p>
""",
 faqs=[
  ("Can VLC play IPTV?", "Yes. VLC can open an IPTV M3U playlist URL via Open Network Stream and play the channels."),
  ("How do I open an M3U playlist in VLC?", "Choose Media \u2192 Open Network Stream (or File \u2192 Open Network on Mac), paste the M3U URL and press Play."),
  ("Does VLC show an IPTV TV guide?", "No. VLC doesn't display EPG data. Use a dedicated IPTV player if you want a guide."),
  ("How do I stop IPTV buffering in VLC?", "Increase network caching in VLC's advanced preferences to around 3000 ms and use a wired connection."),
 ],
 related=["iptv-pc-mac", "iptv-m3u-playlist", "kodi-iptv", "iptv-smarters-pro", "iptv-apps", "iptv-buffering-fix", "plex-iptv", "iptv-free-trial"],
),

dict(
 slug="kodi-iptv", nav="Kodi IPTV", cluster="App", parent=APP, img="scarface", pos="center 30%",
 title="Kodi IPTV Setup: PVR IPTV Simple Client & M3U (2026)",
 desc="Set up IPTV on Kodi with the official PVR IPTV Simple Client: add your M3U playlist and XMLTV EPG, enable the TV guide, and fix common Kodi Live TV issues.",
 h1="Kodi IPTV: set up live TV with PVR IPTV Simple Client",
 eyebrow="Kodi",
 lede="Kodi can be a superb IPTV front-end, with a full TV guide and recordings, using the official PVR IPTV Simple Client add-on. No unofficial add-ons needed.",
 answer="To watch IPTV on Kodi, go to Add-ons \u2192 Install from repository \u2192 PVR clients \u2192 PVR IPTV Simple Client, install and configure it: set Location to Remote path, paste your Mojo4K M3U URL, add the XMLTV EPG URL under EPG settings, then restart Kodi. Your channels appear under TV in the main menu.",
 card="Official PVR IPTV Simple Client setup with M3U and XMLTV guide.",
 body="""
<h2>Why use Kodi for IPTV?</h2>
<p>Kodi is a free, open-source media centre for Windows, Mac, Linux, Android and Fire TV. With the official <strong>PVR IPTV Simple Client</strong> you get a TV guide, channel groups and timeshift inside the same app you use for your local media. It's a great option for home-theatre PCs and Nvidia Shield owners.</p>
<p class="note"><b>Stick to official add-ons</b>Third-party Kodi \u201cbuilds\u201d and unofficial repositories are a common source of malware and broken streams. Everything on this page uses the official Kodi repository.</p>

<h2>Install PVR IPTV Simple Client</h2>
<ol class="howto">
<li>Open Kodi and go to <strong>Add-ons</strong>.</li>
<li>Choose <strong>Install from repository \u2192 Kodi Add-on repository \u2192 PVR clients</strong>.</li>
<li>Select <strong>PVR IPTV Simple Client</strong> and click <strong>Install</strong>.</li>
</ol>

<h2>Add your Mojo4K playlist and EPG</h2>
<ol class="howto">
<li>Open the add-on and click <strong>Configure</strong> (on newer versions, <strong>Add add-on configuration</strong>).</li>
<li>Under <strong>General</strong>, set <strong>Location</strong> to <strong>Remote path (Internet address)</strong> and paste your M3U URL.</li>
<li>Under <strong>EPG settings</strong>, set Location to Remote path and paste the XMLTV EPG URL we provide.</li>
<li>Click OK, enable the add-on if prompted, and restart Kodi.</li>
<li>Open <strong>TV</strong> from the main menu to see channels and <strong>Guide</strong> for the EPG.</li>
</ol>

<h2>Recommended Kodi settings</h2>
<ul>
<li><strong>Settings \u2192 PVR &amp; Live TV \u2192 Guide:</strong> set how many days to display.</li>
<li><strong>Settings \u2192 Player \u2192 Videos:</strong> enable \u201cAdjust display refresh rate\u201d for smoother sports.</li>
<li>Enable <strong>catch-up</strong> in the add-on's Catchup settings if your channels support it.</li>
</ul>

<h2>Kodi IPTV troubleshooting</h2>
<p><strong>\u201cNo channels\u201d:</strong> confirm the M3U URL in a browser or <a href="/vlc-iptv/">VLC</a>. <strong>Guide empty:</strong> check the EPG URL and clear data under Settings \u2192 PVR &amp; Live TV \u2192 General \u2192 Clear data. <strong>Buffering:</strong> see <a href="/iptv-buffering-fix/">buffering fixes</a>.</p>

<h2>Kodi vs dedicated IPTV players</h2>
<p>Kodi is powerful but more fiddly than <a href="/tivimate/">TiviMate</a>. If you want IPTV alongside your own media library on a server, also see <a href="/plex-iptv/">IPTV with Plex, Jellyfin and Emby</a>.</p>
""",
 faqs=[
  ("How do I add IPTV to Kodi?", "Install the official PVR IPTV Simple Client from the Kodi repository, enter your M3U URL as a remote path, add the XMLTV EPG URL, and restart Kodi."),
  ("Is IPTV on Kodi legal?", "Kodi and the PVR IPTV Simple Client are legal, open-source software. Legality depends on the content source, as with any IPTV service."),
  ("Can I get a TV guide in Kodi?", "Yes. Add an XMLTV EPG URL in the PVR IPTV Simple Client's EPG settings and open Guide under TV."),
  ("Does Kodi IPTV work on Firestick?", "Yes. Kodi runs on Fire TV devices and the PVR IPTV Simple Client works the same way."),
 ],
 related=["plex-iptv", "vlc-iptv", "iptv-m3u-playlist", "iptv-pc-mac", "iptv-android-tv", "iptv-apps", "tivimate", "iptv-free-trial"],
),

dict(
 slug="plex-iptv", nav="Plex, Jellyfin & Emby", cluster="App", parent=APP, img="family-feud", pos="center 30%",
 title="IPTV in Plex, Jellyfin & Emby: M3U Live TV Setup",
 desc="Add IPTV live TV to Plex, Jellyfin or Emby: Jellyfin's built-in M3U tuner, Emby's M3U support, and using Threadfin or xTeVe to bring M3U playlists into Plex.",
 h1="IPTV in Plex, Jellyfin and Emby",
 eyebrow="Media servers",
 lede="Already run a home media server? You can add your IPTV channels to it so live TV sits next to your movies, with one guide on every client.",
 answer="Jellyfin and Emby support IPTV natively: add an M3U tuner with your Mojo4K playlist URL and an XMLTV guide in the Live TV settings. Plex doesn't accept M3U playlists directly; its Live TV & DVR (which requires Plex Pass) expects an HDHomeRun-style tuner, so you run a proxy such as Threadfin or xTeVe that presents your M3U as a virtual tuner.",
 card="Bring your IPTV channels into Jellyfin, Emby or Plex with an M3U tuner.",
 body="""
<h2>Which media server is easiest for IPTV?</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Server</th><th>M3U support</th><th>Guide</th><th>Notes</th></tr></thead>
<tbody>
<tr><td>Jellyfin</td><td>Built in (M3U tuner)</td><td>XMLTV</td><td>Free and open source; easiest</td></tr>
<tr><td>Emby</td><td>Built in (M3U tuner)</td><td>XMLTV</td><td>Some Live TV features need Emby Premiere</td></tr>
<tr><td>Plex</td><td>Via proxy (Threadfin / xTeVe)</td><td>XMLTV via proxy</td><td>Live TV &amp; DVR needs Plex Pass</td></tr>
</tbody></table></div>

<h2>Jellyfin IPTV setup</h2>
<ol class="howto">
<li>Open the Jellyfin dashboard and go to <strong>Live TV</strong>.</li>
<li>Under <strong>Tuner devices</strong>, click + and choose <strong>M3U Tuner</strong>.</li>
<li>Paste your Mojo4K M3U URL and save.</li>
<li>Under <strong>TV guide data providers</strong>, add <strong>XMLTV</strong> and paste the EPG URL.</li>
<li>Map channels if prompted, then refresh the guide data.</li>
</ol>

<h2>Emby IPTV setup</h2>
<p>In the Emby server dashboard, open <strong>Live TV</strong>, add a tuner of type <strong>M3U</strong> with your playlist URL, then add an <strong>XMLTV</strong> guide source. Refresh the guide and channels appear in every Emby app.</p>

<h2>Plex IPTV setup with Threadfin or xTeVe</h2>
<ol class="howto">
<li>Install <strong>Threadfin</strong> (the maintained successor to xTeVe) on the same network as your Plex server, for example in Docker.</li>
<li>In Threadfin, add your M3U playlist and XMLTV EPG, and choose which channels to expose.</li>
<li>In Plex, go to <strong>Settings \u2192 Live TV &amp; DVR \u2192 Set up Plex DVR</strong>. Plex detects Threadfin as an HDHomeRun tuner.</li>
<li>Point the guide at Threadfin's XMLTV output and finish the wizard.</li>
</ol>
<p>Keep the number of exposed channels sensible: Plex works best with a curated list of channels you actually watch.</p>

<h2>Tips</h2>
<ul>
<li>Your plan's device limit applies to simultaneous streams through the server too; a 2-device plan allows two live channels at once.</li>
<li>Transcoding live 4K is demanding; let clients direct-play where possible.</li>
<li>For simpler setups, a dedicated player such as <a href="/tivimate/">TiviMate</a> or <a href="/kodi-iptv/">Kodi</a> may be all you need.</li>
</ul>
<p>Background on playlist formats: <a href="/iptv-m3u-playlist/">M3U playlists</a> and <a href="/xtream-codes-iptv/">Xtream Codes</a>.</p>
""",
 faqs=[
  ("Can Plex play IPTV M3U playlists?", "Not directly. Plex Live TV & DVR expects a tuner, so you use a proxy like Threadfin or xTeVe to present your M3U as a virtual HDHomeRun tuner. Live TV & DVR requires Plex Pass."),
  ("Does Jellyfin support IPTV?", "Yes. Jellyfin has a built-in M3U tuner and XMLTV guide support under Live TV in the dashboard."),
  ("Does Emby support IPTV?", "Yes. Emby can add an M3U tuner and XMLTV guide. Some Live TV features require Emby Premiere."),
  ("How many streams can I watch through my media server?", "As many as your IPTV plan allows at the same time. A 2-device plan supports two simultaneous live channels."),
 ],
 related=["kodi-iptv", "vlc-iptv", "iptv-m3u-playlist", "xtream-codes-iptv", "iptv-apps", "iptv-pc-mac", "iptv-subscription", "iptv-free-trial"],
),
]
