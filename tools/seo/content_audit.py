# Dec 2026 deep SEO audit pass, merged by build.py after content_boost.
# - pk:        primary keyword, moved to the front of the page's keyword list
# - lede:      rewritten so the primary keyword appears in the first paragraph
# - desc:      meta descriptions trimmed to 120-160 characters
# - body_add:  depth sections for pages whose article body was under ~330 words
# - sources:   outbound authority links (default per cluster, overridable per page)

# ---------------------------------------------------------------- outbound sources
W_IPTV = ("Internet Protocol television (Wikipedia)", "https://en.wikipedia.org/wiki/Internet_Protocol_television")
W_M3U = ("M3U playlist format (Wikipedia)", "https://en.wikipedia.org/wiki/M3U")
HLS = ("HTTP Live Streaming, RFC 8216 (IETF)", "https://datatracker.ietf.org/doc/html/rfc8216")
CRTC = ("Canadian Radio-television and Telecommunications Commission (CRTC)", "https://crtc.gc.ca/eng/home-accueil.htm")
CRTC_NET = ("CRTC: Broadband Fund and internet access in Canada", "https://crtc.gc.ca/eng/internet/internet.htm")
CIRA = ("CIRA Internet Performance Test (free Canadian speed test)", "https://performance.cira.ca/")
COPY = ("Copyright Act of Canada (Justice Laws Website)", "https://laws-lois.justice.gc.ca/eng/acts/C-42/")
CAFC = ("Canadian Anti-Fraud Centre", "https://antifraudcentre-centreantifraude.ca/")
CYBER = ("Get Cyber Safe (Government of Canada)", "https://www.getcybersafe.gc.ca/")
NFLX = ("Netflix: recommended internet speeds for HD and 4K", "https://help.netflix.com/en/node/306")
HEVC = ("High Efficiency Video Coding, H.265 (Wikipedia)", "https://en.wikipedia.org/wiki/High_Efficiency_Video_Coding")
HDR = ("High-dynamic-range television (Wikipedia)", "https://en.wikipedia.org/wiki/High-dynamic-range_television")
XMLTV = ("XMLTV electronic programme guide format", "https://wiki.xmltv.org/")
FIRE = ("Amazon Fire TV device specifications (Amazon Developer)", "https://developer.amazon.com/docs/device-specs/device-specifications.html")
ANDTV = ("Android TV (Google)", "https://www.android.com/tv/")
GTV = ("Google TV (Google)", "https://tv.google/")
APPLETV = ("Apple TV 4K (Apple Canada)", "https://www.apple.com/ca/apple-tv-4k/")
ROKU = ("Roku Canada", "https://www.roku.com/en-ca")
TIZEN = ("Samsung Smart TV platform (Samsung Developers)", "https://developer.samsung.com/smarttv/")
WEBOS = ("LG webOS TV platform (LG Developers)", "https://webostv.developer.lge.com/")
VIDAA = ("VIDAA smart TV platform", "https://www.vidaa.com/")
FORMULER = ("Formuler (official site)", "https://formuler.tv/")
VLC = ("VLC media player (VideoLAN)", "https://www.videolan.org/vlc/")
KODI = ("PVR IPTV Simple Client (official Kodi wiki)", "https://kodi.wiki/view/Add-on:PVR_IPTV_Simple_Client")
PLEX = ("Plex Live TV and DVR (Plex Support)", "https://support.plex.tv/articles/225877347-live-tv-dvr/")
JELLY = ("Jellyfin Live TV documentation", "https://jellyfin.org/docs/general/server/live-tv/")
TIVI = ("TiviMate IPTV Player on Google Play", "https://play.google.com/store/apps/details?id=ar.tvplayer.tv")
SMARTERS = ("IPTV Smarters (official site)", "https://www.iptvsmarters.com/")
SIPTV = ("Smart IPTV (official site)", "https://siptv.app/")
AFTV = ("AFTVnews, developer of the Downloader app", "https://www.aftvnews.com/")
PLUTO = ("Pluto TV (official site)", "https://pluto.tv/")
GEM = ("CBC Gem (free Canadian streaming)", "https://gem.cbc.ca/")
NHL = ("NHL (official site)", "https://www.nhl.com/")
NBA = ("NBA (official site)", "https://www.nba.com/")
RAPTORS = ("Toronto Raptors (official site)", "https://www.nba.com/raptors/")
UFC = ("UFC (official site)", "https://www.ufc.com/")
F1 = ("Formula 1 (official site)", "https://www.formula1.com/")
EPL = ("Premier League (official site)", "https://www.premierleague.com/")
UEFA = ("UEFA (official site)", "https://www.uefa.com/")
COMP = ("Competition Bureau Canada: consumer protection", "https://competition-bureau.canada.ca/")

SOURCES_DEFAULT = [W_IPTV, CRTC, CIRA]
SOURCES = {
  "Pillar": [CRTC, CRTC_NET, COPY, CIRA],
  "Buyer's guide": [COMP, CAFC, CIRA, W_IPTV],
  "Pricing": [COMP, CAFC, CRTC],
  "Free trial": [CIRA, NFLX, CAFC],
  "Sports": [NHL, NBA, UFC, F1, CIRA],
  "Quality": [HEVC, HDR, NFLX, CIRA],
  "Service": [W_IPTV, CRTC, CIRA],
  "Edmonton": [CRTC_NET, CIRA, NHL],
  "Local": [CRTC_NET, CIRA, W_IPTV],
  "Québec": [CRTC, CIRA, NHL],
  "Devices hub": [FIRE, ANDTV, APPLETV, TIZEN, WEBOS],
  "Device": [FIRE, ANDTV, CIRA],
  "Apps hub": [TIVI, SMARTERS, VLC, W_M3U],
  "App": [W_M3U, XMLTV, CIRA],
  "Guide": [W_IPTV, W_M3U, CRTC],
  "Troubleshooting": [CIRA, NFLX, CRTC_NET],
  "Providers": [COMP, CAFC, CYBER],
  "Tools": [W_M3U, HLS, CYBER],
  "FAQ hub": [W_IPTV, CRTC, CIRA],
  "fr": [("Télévision sur IP (Wikipédia)", "https://fr.wikipedia.org/wiki/T%C3%A9l%C3%A9vision_sur_IP"),
         ("CRTC : Conseil de la radiodiffusion et des télécommunications canadiennes", "https://crtc.gc.ca/fra/home-accueil.htm"),
         ("Test de performance Internet de l’ACEI (CIRA)", "https://performance.cira.ca/")],
}
FR_LEGAL = [("Loi sur le droit d’auteur (site Web de la législation, Justice Canada)", "https://laws-lois.justice.gc.ca/fra/lois/C-42/"),
            ("CRTC : Conseil de la radiodiffusion et des télécommunications canadiennes", "https://crtc.gc.ca/fra/home-accueil.htm"),
            ("Centre antifraude du Canada", "https://antifraudcentre-centreantifraude.ca/index-fra.htm")]
FR_M3U = [("Format de liste M3U (Wikipédia)", "https://fr.wikipedia.org/wiki/M3U"),
          ("Lecteur multimédia VLC (VideoLAN)", "https://www.videolan.org/vlc/index.fr.html"),
          ("Format de guide XMLTV", "https://wiki.xmltv.org/")]

AUDIT = {}
def A(slug, **kw): AUDIT.setdefault(slug, {}).update(kw)

# ---------------------------------------------------------------- per-page sources
for _s, _src in {
  "iptv-firestick": [FIRE, AFTV, TIVI, CIRA], "downloader-app-iptv": [AFTV, FIRE, CYBER],
  "iptv-android-tv": [ANDTV, GTV, TIVI], "iptv-chromecast": [GTV, ANDTV, CIRA],
  "iptv-apple-tv": [APPLETV, HLS, CIRA], "iptv-roku": [ROKU, CIRA, W_IPTV],
  "iptv-samsung-tv": [TIZEN, CIRA, W_M3U], "iptv-lg-tv": [WEBOS, CIRA, W_M3U], "iptv-hisense-tv": [VIDAA, GTV, CIRA],
  "formuler-z11": [FORMULER, HEVC, CIRA], "formuler-box": [FORMULER, HEVC, CIRA], "mytvonline": [FORMULER, W_M3U, XMLTV],
  "iptv-box": [ANDTV, FIRE, HEVC], "iptv-box-brands": [ANDTV, HEVC, CIRA],
  "tivimate": [TIVI, XMLTV, W_M3U], "iptv-smarters-pro": [SMARTERS, W_M3U, CYBER], "smarters-player-lite": [SMARTERS, APPLETV, W_M3U],
  "smart-iptv": [SIPTV, TIZEN, WEBOS], "vlc-iptv": [VLC, W_M3U, HLS], "kodi-iptv": [KODI, XMLTV, W_M3U],
  "plex-iptv": [PLEX, JELLY, XMLTV], "iptv-pc-mac": [VLC, W_M3U, CIRA], "iptv-web-player": [HLS, W_M3U, CYBER],
  "4k-iptv": [HEVC, HDR, NFLX, CIRA], "iptv-buffering-fix": [CIRA, NFLX, CRTC_NET, HEVC],
  "is-iptv-legal-canada": [COPY, CRTC, CAFC], "what-is-iptv": [W_IPTV, HLS, CRTC],
  "iptv-m3u-playlist": [W_M3U, HLS, XMLTV], "xtream-codes-iptv": [W_M3U, HLS, CYBER], "iptv-server": [HLS, W_IPTV, CYBER],
  "iptv-checker": [W_M3U, HLS, CYBER], "pluto-tv-iptv": [PLUTO, GEM, CRTC],
  "iptv-nba": [NBA, RAPTORS, CIRA], "iptv-ufc": [UFC, CIRA, HEVC], "iptv-f1": [F1, CIRA, HDR],
  "iptv-soccer": [EPL, UEFA, CIRA], "iptv-vod": [XMLTV, HEVC, CIRA], "international-iptv": [W_IPTV, CRTC, CIRA],
  "iptv-reddit": [CAFC, CYBER, COMP], "iptv-reseller": [COMP, CAFC, CYBER], "iptv-alternatives": [COMP, CAFC, CYBER],
  "fr/iptv-legal": FR_LEGAL, "fr/liste-m3u-iptv": FR_M3U, "fr/lecteur-iptv": FR_M3U,
}.items():
    A(_s, sources=_src)

# ---------------------------------------------------------------- meta descriptions over 160 chars
A("xtream-codes-iptv", desc="What an Xtream Codes IPTV login is: server URL, username and password, which apps support it, how it compares to M3U and how to fix login errors.")
A("iptv-f1", desc="Watch Formula 1 on IPTV in Canada: every race, qualifying and practice, start times by time zone, the Canadian Grand Prix and catch-up for overnight races.")
A("smart-tv-iptv-players", desc="Smart TV IPTV players for Samsung and LG compared: IBO Player Pro, SET IPTV, SmartOne, Duplecast, Purple Player and more, with MAC activation explained.")
A("fr/liste-m3u-iptv", desc="Liste M3U IPTV : définition, différence avec M3U8 et Xtream Codes, ajout dans TiviMate, VLC ou Smart IPTV, et pourquoi éviter les listes gratuites.")
A("iptv-roku", desc="Can you watch IPTV on Roku? The honest 2026 answer: why Roku limits IPTV players, the screen-mirroring workarounds and the better $40 alternative.")
A("iptv-smarters-pro", desc="IPTV Smarters Pro guide: download it safely, log in with Xtream Codes or M3U on Firestick, Android, iPhone, Windows and Mac, and fix common errors.")

# ---------------------------------------------------------------- primary keyword in the first paragraph
A("iptv-canada", pk="iptv canada",
  lede="IPTV Canada, explained in one place: what Canadians ask before switching from cable or satellite, what it costs, which devices work and how to test a service before you pay.")
A("best-iptv-canada", pk="best iptv in canada",
  lede="Choosing the best IPTV in Canada is hard when most “best of” lists are written by the providers themselves. Here is the independent checklist we would use if we were buying.")
A("iptv-free-trial", pk="free iptv trial",
  lede="Our free IPTV trial gives you 24 hours of full access: test every channel, the TV guide and 4K picture quality on your own TV and internet connection before you spend a cent.")
A("iptv-sports", pk="iptv for sports",
  lede="IPTV for sports means hockey night, NFL Sunday, fight night and race weekend without juggling four streaming apps. Here's what to look for in sports IPTV and what Mojo4K covers.")
A("iptv-quebec", pk="iptv québec",
  lede="IPTV Québec for households in Montreal, Québec City, Laval, Gatineau and the rest of the province who want bilingual TV, Canadiens games and no cable contract.")
A("fr/iptv-quebec", pk="iptv québec",
  lede="L’IPTV au Québec pour les foyers de Montréal, Québec, Laval, Gatineau et des régions qui veulent une télé bilingue, les matchs du Canadien et aucun contrat de câble.")
A("iptv-devices", pk="iptv devices",
  lede="Mojo4K works on almost all IPTV devices: anything with a screen and an internet connection. Choose yours for step-by-step setup, the best app to use and fixes for common problems.")
A("iptv-firestick", pk="iptv on firestick",
  lede="IPTV on Firestick is the most popular way to watch in Canada. Here's how to set up your Fire TV Stick properly in about ten minutes, which model to buy and which app to use.")
A("iptv-samsung-tv", pk="iptv on samsung tv",
  lede="You don't need a box to watch IPTV on a Samsung TV. Install a player from the Samsung Apps store, add your playlist and you're watching in minutes.")
A("iptv-lg-tv", pk="iptv on lg tv",
  lede="IPTV on an LG TV needs no extra box: webOS runs several good IPTV players straight from the LG Content Store. Here's which app to pick and how to set it up.")
A("iptv-apple-tv", pk="iptv on apple tv",
  lede="IPTV on Apple TV, iPhone and iPad is easy: Apple devices have some of the best-designed IPTV players available, and no sideloading is needed because everything comes from the App Store.")
A("iptv-roku", pk="iptv on roku",
  lede="Roku is a great streaming platform, but IPTV on Roku is harder than on any other device. Here's the honest picture and the options that actually work.")
A("iptv-pc-mac", pk="iptv on pc",
  lede="Watching IPTV on PC or Mac works perfectly, whether it's a second game while you work or a movie in bed. Here are the best players for Windows and macOS and how to set them up.")
A("iptv-android-tv", pk="iptv on android tv",
  lede="IPTV on Android TV is the best experience you can get: every major player is available, apps install from the Play Store and 4K playback is excellent on Google TV and Nvidia Shield.")
A("vlc-iptv", pk="iptv on vlc",
  lede="Watching IPTV on VLC is the fastest way to test a playlist on almost any device. VLC is free, open source and already installed on many computers.")
A("kodi-iptv", pk="kodi iptv",
  lede="Kodi IPTV setup takes ten minutes with the official PVR IPTV Simple Client add-on, and turns Kodi into a superb live TV front-end with a full guide and recordings. No unofficial add-ons needed.")
A("plex-iptv", pk="iptv in plex",
  lede="Already run a home media server? You can add IPTV in Plex, Jellyfin or Emby so live TV sits next to your movies, with one guide on every client.")
A("what-is-iptv", pk="what is iptv",
  lede="What is IPTV? If you've heard friends talk about IPTV, TiviMate or M3U links and nodded along, this is the five-minute explanation of how internet TV works.")
A("is-iptv-legal-canada", pk="is iptv legal in canada",
  lede="Is IPTV legal in Canada? Some sites promise “100% legal”, others imply you'll be sued for watching. Neither is accurate. Here's what Canadian law and the courts actually say.")
A("iptv-faq", pk="iptv faq",
  lede="This IPTV FAQ gives quick, self-contained answers to the questions we get most often about Mojo4K, devices, apps, plans and setup, with links to the detailed guides.")
A("iptv-near-me", pk="iptv near me",
  lede="Searching for IPTV near me? Whether you're in Toronto, Montréal, Calgary or a small town in the Maritimes, IPTV arrives over your internet line. Here's what “near me” really means, and when a local shop helps.")
A("iptv-cost", pk="iptv cost",
  lede="IPTV cost in Canada ranges from “free” to more than cable. Here's what a fair price looks like in 2026, what makes plans cheaper or pricier, and which deals are worth avoiding.")
A("iptv-reseller", pk="iptv resellers",
  lede="A large share of IPTV brands are IPTV resellers. Whether you're buying from one or thinking of becoming one, here's how the reseller model works and what can go wrong.")
A("iptv-ufc", pk="ufc on iptv",
  lede="Watching UFC on IPTV is the hardest test for any service: millions of viewers tune in for the same main event at the same minute. Here's how to watch UFC and boxing without missing the finish.")
A("iptv-soccer", pk="soccer on iptv",
  lede="Soccer on IPTV solves the time-zone problem: European matches kick off while most of Canada is at work or barely awake, and catch-up plus international sports channels let you follow every league.")
A("iptv-f1", pk="f1 on iptv",
  lede="Watching F1 on IPTV fixes the overnight problem: with races in Asia, Australia and the Middle East airing in the middle of the Canadian night, catch-up lets you watch every session at a sensible hour.")
A("iptv-nba", pk="nba on iptv",
  lede="Watching the NBA on IPTV ends the juggling: between national broadcasts, regional channels and blackouts, following basketball in Canada can mean several subscriptions. IPTV puts every game in one guide.")
A("iptv-vod", pk="iptv vod",
  lede="Live channels are only half of IPTV. IPTV VOD, meaning the on-demand library, catch-up TV and recording, is what lets many households cancel several streaming apps.")
A("international-iptv", pk="international iptv",
  lede="International IPTV lets Canadian households watch the channels they grew up with, from the UK, France, Portugal, Italy, Germany, Poland or the US, alongside Canadian TV, in one guide.")
A("pluto-tv-iptv", pk="pluto tv",
  lede="Pluto TV proves free, legal live TV streaming is real, with hundreds of ad-supported channels. Here's what Pluto TV and other free IPTV services offer in Canada, and where they fall short.")
A("downloader-app-iptv", pk="downloader app",
  lede="The Downloader app is how Fire TV owners install IPTV players that aren't in the Amazon Appstore. Here's how to use it safely, without risky “modded” files.")
A("iptv-chromecast", pk="iptv on chromecast",
  lede="IPTV on Chromecast depends on which model you own: older cast-only dongles and Chromecast with Google TV, which runs full apps, need very different setups. Here's how to do both.")
A("iptv-hisense-tv", pk="iptv on hisense tv",
  lede="IPTV on a Hisense TV, Sony or TCL depends on the operating system your TV runs: VIDAA, Google TV or Roku. Here's how to find yours and which IPTV apps work on each.")
A("formuler-box", pk="formuler box",
  lede="A Formuler box is popular with IPTV users because it feels like a cable box: a proper remote, fast channel zapping and the MyTVOnline app built in. Here's how the Z11, Z10, Z8, ZX and Nano compare.")
A("iptv-box-brands", pk="iptv set-top boxes",
  lede="Beyond Formuler and MAG, a handful of IPTV set-top boxes come up again and again in Canadian discussions: BuzzTV, Dreamlink, TVIP and Ugoos. Here's what each is good at, and which boxes to avoid.")
A("smarters-player-lite", pk="smarters player lite",
  lede="Smarters Player Lite is the version of IPTV Smarters many iPhone and Apple TV users end up with. Here's what it does, how it differs from Smarters Pro, and how to connect Mojo4K.")
A("fr/iptv-legal", pk="iptv légal",
  lede="L’IPTV est-il légal au Canada? C’est l’une des questions les plus posées. Voici une explication en langage clair, sans jargon juridique et sans promesses exagérées.")
A("fr/liste-m3u-iptv", pk="liste m3u iptv",
  lede="La liste M3U IPTV est la clé de votre abonnement : une seule adresse qui contient toutes vos chaînes. Voici comment elle fonctionne et comment l’utiliser dans votre lecteur.")
A("fr/iptv-ne-fonctionne-plus", pk="iptv ne fonctionne plus",
  lede="Votre IPTV ne fonctionne plus ou coupe en plein match? Chaînes qui ne chargent pas, application qui refuse vos identifiants : voici comment trouver la cause en quelques minutes.")

# ---------------------------------------------------------------- depth sections for thin pages
A("iptv-nba", body_add="""
<h2>Canadian channels that carry the NBA</h2>
<p>In Canada, NBA rights are split between a few networks. Raptors games are usually on TSN or Sportsnet, national US games air on ESPN, TNT or ABC, and out-of-market games come through NBA packages. With IPTV you don't need to know who holds which game: search the team name in the EPG, or open the sports category and sort by start time. Our [[iptv-sports|sports IPTV guide]] lists the main Canadian and US sports channels in the line-up.</p>
<h2>Catch-up for late west-coast games</h2>
<p>A Lakers or Warriors game that tips off at 10:30 p.m. Eastern finishes after 1 a.m. Catch-up TV records the channel on the server side, so you can start the game the next morning from the guide without a DVR. Avoid social media until you've watched, and use a player that remembers where you stopped, such as [[tivimate|TiviMate]] or [[implayer|IMPlayer]].</p>
<h2>How much internet speed NBA streaming needs</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Quality</th><th>Minimum speed per screen</th><th>Tip</th></tr></thead>
<tbody>
<tr><td>HD (720p)</td><td>10 Mbps</td><td>Fine for phones and tablets</td></tr>
<tr><td>Full HD (1080p)</td><td>15 Mbps</td><td>Most NBA broadcasts</td></tr>
<tr><td>4K</td><td>25 Mbps</td><td>Selected national games only</td></tr>
</tbody></table></div>
<p>Watching two games on two TVs doubles the requirement, so a 50 Mbps plan is comfortable for a basketball household. If the picture drops at tip-off, follow our [[iptv-buffering-fix|buffering checklist]], and if you are still choosing a service, start with the [[iptv-free-trial|free 24-hour trial]] on a game night.</p>
""", faqs_add=[("What channel are Raptors games on with IPTV?", "Raptors games usually air on TSN or Sportsnet in Canada, and on ESPN, TNT or ABC for national US broadcasts. Search \"Raptors\" in your EPG to find the right channel."),
               ("Can I watch NBA games after they finish?", "Yes. Catch-up TV lets you replay recent games from the guide, which is ideal for late west-coast tip-offs.")],
  related_add=["iptv-canada"])

A("iptv-f1", body_add="""
<h2>Which channels show Formula 1 in Canada</h2>
<p>In Canada, Formula 1 is traditionally broadcast on TSN and RDS in French, and international feeds such as Sky Sports F1 carry every session with their own commentary teams. On IPTV you can pick whichever commentary you prefer: the Canadian broadcast, a UK feed or the French-language coverage that many Québec fans favour. Open the sports category in the EPG and favourite the F1 channels before the season starts so they sit at the top of your list.</p>
<h2>A typical F1 weekend on IPTV</h2>
<ol class="howto">
<li>Friday: practice sessions, often overnight for Asian and Middle East rounds. Let catch-up handle them.</li>
<li>Saturday: qualifying (or the sprint on sprint weekends). Watch live if the time suits, or from catch-up before Sunday.</li>
<li>Sunday: the race. European rounds start around 8 or 9 a.m. Eastern; Americas rounds suit evening viewing.</li>
<li>After the race: replay the highlights or the full broadcast from catch-up if you missed the start.</li>
</ol>
<h2>Getting the best picture for racing</h2>
<p>Racing is fast motion across the whole screen, so it exposes weak streams quickly. Use a wired connection, pick the FHD or 4K feed when available, and turn off motion smoothing on your TV, which can blur onboard shots. Our [[4k-iptv|4K IPTV guide]] explains which devices decode 4K HEVC properly, and the [[iptv-soccer|soccer]] and [[iptv-ufc|UFC]] guides cover the other big international sports.</p>
""", faqs_add=[("Is F1 on IPTV in French?", "Yes. French-language Formula 1 coverage on RDS is part of the sports line-up, alongside English Canadian and international feeds.")])

A("iplaytv-iptvx", body_add="""
<h2>iPlayTV vs IPTVX: which one should you buy?</h2>
<p>Both are paid Apple apps with polished, native interfaces, and both handle Mojo4K's Xtream Codes login well. The choice comes down to how you watch. iPlayTV is the better fit if you mostly flick between live channels with the Siri Remote and want a classic cable-style guide. IPTVX shines if you also watch a lot of on-demand movies and series, thanks to poster artwork, search and a cleaner VOD layout. Each app syncs across iPhone, iPad and Apple TV with the same purchase in many cases, so you only set up your playlist once.</p>
<h2>Before you pay for an Apple IPTV app</h2>
<ul>
<li>Test your Mojo4K login with a free app first, such as [[smarters-player-lite|Smarters Player Lite]], so you know any problem is not the account.</li>
<li>Check the app supports EPG and catch-up for your playlist type (Xtream logins give the richest data).</li>
<li>Look at the App Store's latest update date; actively maintained apps keep up with tvOS changes.</li>
<li>Use the same Apple ID across devices so purchases follow you.</li>
</ul>
<p>Still deciding on hardware? See [[iptv-apple-tv|IPTV on Apple TV]] for model advice, or compare with [[implayer|IMPlayer]], which also runs on Android TV if your household mixes platforms.</p>
""")

A("international-iptv", body_add="""
<h2>Popular international channel packs for Canadian households</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Community</th><th>What viewers usually look for</th></tr></thead>
<tbody>
<tr><td>UK</td><td>BBC and ITV entertainment, Premier League coverage, British news</td></tr>
<tr><td>France and Belgium</td><td>French news, ligue de football, films and series in French</td></tr>
<tr><td>Portugal and Brazil</td><td>Portuguese news, Liga Portugal, novelas</td></tr>
<tr><td>Italy</td><td>Serie A, Italian news and variety shows</td></tr>
<tr><td>Germany and Poland</td><td>Bundesliga, national news, entertainment</td></tr>
<tr><td>USA</td><td>Network affiliates, US news and sports networks</td></tr>
</tbody></table></div>
<p>Channel availability varies with rights and can change during the year, so use the [[iptv-free-trial|free 24-hour trial]] to confirm the exact channels you care about before choosing a plan.</p>
<h2>One subscription instead of several</h2>
<p>Many families in Canada pay for a Canadian TV service plus one or two ethnic or international add-ons. A single [[premium-iptv|premium IPTV]] subscription with international categories can replace that stack, and every channel sits in one guide with Canadian channels. If you live in Québec and want both French-language and international TV, see [[iptv-quebec|IPTV Québec]]. For an overview of the whole line-up, start at [[iptv-canada|IPTV Canada]].</p>
""")

A("xciptv", body_add="""
<h2>Is XCIPTV safe to install?</h2>
<p>XCIPTV is a legitimate player, but because it's not always listed in the Amazon Appstore, many people find copies on random websites. Only install it from a source you trust, and never from a link that also asks for payment or bundles a playlist. On Fire TV, use the official [[downloader-app-iptv|Downloader app]] and delete the installer file after setup to free space. If you'd rather avoid sideloading entirely, [[iptv-smarters-pro|IPTV Smarters Pro]] and [[tivimate|TiviMate]] are available through official stores on most devices.</p>
<h2>Who XCIPTV suits best</h2>
<ul>
<li>Owners of older or low-memory Android boxes and Fire TV Sticks, where heavier apps feel slow.</li>
<li>People who want a simple, free interface with live TV, VOD and catch-up in one place.</li>
<li>Households that like custom themes and big, readable tiles from the sofa.</li>
</ul>
<p>If you want advanced features like multi-view, recording schedules or a fast grid guide, TiviMate is the upgrade. Compare all options in [[android-iptv-players|Android IPTV players]].</p>
""")

A("iptv-vod", body_add="""
<h2>VOD vs catch-up vs recording: what's the difference?</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Feature</th><th>What it is</th><th>Best for</th></tr></thead>
<tbody>
<tr><td>VOD library</td><td>Movies and series you can start any time</td><td>Film nights, binge-watching</td></tr>
<tr><td>Catch-up TV</td><td>Replay of live channels for a set number of days</td><td>Missed games, late shows, other time zones</td></tr>
<tr><td>Recording (PVR)</td><td>Your player saves a live channel to local or USB storage</td><td>Keeping a broadcast for weeks</td></tr>
</tbody></table></div>
<h2>Can IPTV VOD replace other streaming apps?</h2>
<p>For many households it replaces several paid apps, because new movies and series are added to the Mojo4K library regularly and appear in the same app as your live channels. It won't replicate every original's interface or downloads for offline viewing, so some people keep one favourite service. Run the [[iptv-free-trial|free trial]] and browse the VOD categories for the shows you actually watch. Our [[iptv-cost|IPTV price guide]] shows how the savings add up, and [[premium-iptv|premium IPTV]] explains what separates a good library from a padded one.</p>
""")

A("smarters-player-lite", body_add="""
<h2>Smarters Player Lite settings worth changing</h2>
<ul>
<li><strong>EPG time shift:</strong> match your province so the guide lines up with live programmes.</li>
<li><strong>Player selection:</strong> if a channel won't start, switch between the native and built-in player in settings.</li>
<li><strong>Parental control:</strong> lock adult or mature categories with a PIN.</li>
<li><strong>Automatic EPG update:</strong> turn it on so the guide refreshes daily without you having to reload it.</li>
</ul>
<h2>Is Smarters Player Lite free?</h2>
<p>The app is free to download from the App Store, with optional in-app purchases for extra features or to remove ads on some versions. It contains no channels: you add your own Mojo4K Xtream login or M3U link. If you see "Smarters Player Lite" offered with a subscription built in, that's a reseller bundle, not the official app; read [[iptv-reseller|IPTV resellers explained]] to understand the risks. For a more premium Apple experience, compare [[iplaytv-iptvx|iPlayTV and IPTVX]] or [[implayer|IMPlayer]].</p>
""")

A("vlc-iptv", body_add="""
<h2>VLC IPTV playlist tips</h2>
<p>VLC opens your whole Mojo4K M3U playlist as one long list, so a few habits make it much easier to use:</p>
<ul>
<li>Open the playlist view (Ctrl+L on Windows, Cmd+Shift+P on Mac) and use the search box to find a channel by name.</li>
<li>Save a smaller playlist of favourites with <strong>Media → Save Playlist to File</strong> for faster loading.</li>
<li>If a 4K channel stutters, enable hardware-accelerated decoding in <strong>Preferences → Input / Codecs</strong>.</li>
<li>Increase <strong>Network caching</strong> to 3,000 ms on unstable Wi-Fi to smooth out short drops.</li>
</ul>
<h2>When to move from VLC to a real IPTV app</h2>
<p>VLC has no TV guide, no catch-up and no VOD posters, so it's a testing tool rather than a living-room experience. Once you know your link works, install [[iptv-smarters-pro|IPTV Smarters Pro]] on a computer, or a proper TV app such as [[tivimate|TiviMate]]. See [[iptv-pc-mac|IPTV on PC and Mac]] for desktop options and [[fr/liste-m3u-iptv|liste M3U IPTV]] for a French explanation of playlists.</p>
""")

A("flix-iptv", body_add="""
<h2>Flix IPTV activation and pricing</h2>
<p>Flix IPTV is a player, not a channel provider. After the free trial period, the developer charges a small activation fee per TV, paid on their own website using the MAC address shown in the app. That fee is separate from your Mojo4K subscription and goes to the app developer. Before you pay for activation, test your Mojo4K login during the trial so you know everything works on your TV and network.</p>
<h2>Troubleshooting Flix IPTV</h2>
<ul>
<li><strong>Playlist won't load:</strong> re-upload it on the developer's playlist page, then restart the app.</li>
<li><strong>No EPG:</strong> use the Xtream login instead of a plain M3U link, which carries guide data.</li>
<li><strong>Black screen on some channels:</strong> switch the player engine in settings.</li>
<li><strong>Freezing:</strong> follow our [[iptv-buffering-fix|IPTV buffering fixes]].</li>
</ul>
<p>Not sure Flix is right for your TV? Read [[iptv-samsung-tv|IPTV on Samsung TV]] or [[iptv-lg-tv|IPTV on LG TV]], or skip TV apps entirely with a [[iptv-firestick|Fire TV Stick]].</p>
""")

A("formuler-box", body_add="""
<h2>Which Formuler box should you buy?</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>If you want...</th><th>Choose</th></tr></thead>
<tbody>
<tr><td>The best all-round IPTV box today</td><td>Formuler Z11 Pro Max</td></tr>
<tr><td>A cheaper 4K option</td><td>Formuler Z11 Pro or a discounted Z10 Pro</td></tr>
<tr><td>A second TV or bedroom</td><td>Formuler Nano or an older Z8</td></tr>
<tr><td>Built-in storage for recordings</td><td>A Z11 Pro Max with a USB drive</td></tr>
</tbody></table></div>
<p>Full specs and setup for the flagship are in our [[formuler-z11|Formuler Z11 guide]].</p>
<h2>Where to buy a Formuler box in Canada</h2>
<p>Formuler boxes are sold through specialist dealers and online stores rather than big-box retailers. Buy from an authorised dealer that offers a warranty, and avoid boxes sold "with subscription included", which lock you into the seller's service. Then add your own Mojo4K login in MyTVOnline 3; see [[mytvonline|our MyTVOnline guide]]. Compare with other dedicated boxes in [[iptv-box-brands|IPTV set-top boxes compared]] and [[mag-box-iptv|MAG boxes]].</p>
""")

A("plex-iptv", body_add="""
<h2>Hardware you need for IPTV in Plex or Jellyfin</h2>
<p>Live TV adds load to your media server, especially if it has to transcode for phones or remote viewers. A modern Intel CPU with Quick Sync, or a GPU supported by your server software, handles several transcoded streams; an older NAS may only manage direct play. If your clients are Android TV, Fire TV or Apple TV on the same network, direct play keeps CPU use low and quality high.</p>
<h2>EPG and channel mapping tips</h2>
<ul>
<li>Use the XMLTV guide URL from your Mojo4K account so programme data lines up with your channels.</li>
<li>Import only the categories you watch; a 50,000-channel list slows every server down.</li>
<li>Map channel numbers in Threadfin or xTeVe so the guide order stays consistent across clients.</li>
<li>Schedule the guide refresh once a day, overnight.</li>
</ul>
<p>Prefer something simpler? [[kodi-iptv|Kodi IPTV]] gives a similar guide on a single device, and [[tivimate|TiviMate]] includes recording without a server. Our [[iptv-m3u-playlist|M3U playlist guide]] explains the playlist and EPG formats.</p>
""")

A("iptv-soccer", body_add="""
<h2>Kick-off times in Canada for major leagues</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>League</th><th>Typical Eastern time</th><th>Typical Pacific time</th></tr></thead>
<tbody>
<tr><td>Premier League (Saturday)</td><td>7:30 a.m. to 12:30 p.m.</td><td>4:30 to 9:30 a.m.</td></tr>
<tr><td>Champions League (midweek)</td><td>12:45 and 3:00 p.m.</td><td>9:45 a.m. and 12:00 p.m.</td></tr>
<tr><td>La Liga and Serie A</td><td>8:00 a.m. to 3:00 p.m.</td><td>5:00 a.m. to 12:00 p.m.</td></tr>
<tr><td>MLS and Canadian Premier League</td><td>Evenings</td><td>Afternoons and evenings</td></tr>
</tbody></table></div>
<p>Times shift with daylight saving in Europe and North America, so the gap is one hour different for a few weeks each spring and autumn. Catch-up TV means a weekday Champions League match can wait until after work.</p>
<h2>Commentary in your language</h2>
<p>Because IPTV carries international sports channels, you can often choose English, French, Spanish, Portuguese or Italian commentary for the same match. French-speaking fans should see [[iptv-quebec|IPTV Québec]], and households following clubs from home will find more in [[international-iptv|international IPTV]]. For other sports, see [[iptv-f1|F1]], [[iptv-nba|NBA]] and [[iptv-ufc|UFC on IPTV]].</p>
""")

A("iptv-pc-mac", body_add="""
<h2>Minimum computer specs for smooth IPTV</h2>
<ul>
<li><strong>Full HD:</strong> any computer from the last eight years with a recent browser or player.</li>
<li><strong>4K:</strong> a CPU or GPU with hardware HEVC decoding (Intel 7th gen or newer, Apple silicon, recent AMD or Nvidia GPUs) and a 4K display.</li>
<li><strong>Network:</strong> Ethernet or 5 GHz Wi-Fi; laptops on 2.4 GHz Wi-Fi in a busy building are the most common cause of buffering.</li>
</ul>
<h2>Sending IPTV from your computer to the TV</h2>
<p>You can connect a laptop to the TV with an HDMI cable for the most reliable picture. Casting from a browser tab works for some streams but adds delay and drops quality, which matters during live sport. If you want IPTV on the TV every day, a $40 [[iptv-firestick|Fire TV Stick]] or a [[iptv-android-tv|Google TV device]] is a better long-term solution than a laptop. For playing streams directly in a browser, read our [[iptv-web-player|IPTV web player guide]], and for quick tests use [[vlc-iptv|VLC]].</p>
""")

A("mytvonline", body_add="""
<h2>MyTVOnline 3 features worth using</h2>
<ul>
<li><strong>Catch-up:</strong> channels with a clock icon can be replayed from the guide for several days.</li>
<li><strong>Recording:</strong> plug in a USB drive and record from the EPG, including series recordings on supported models.</li>
<li><strong>Multi-screen:</strong> recent Formuler models can show several channels at once, which is handy for sports nights.</li>
<li><strong>Favourites and groups:</strong> build your own channel lists so the 50,000-channel line-up stays manageable.</li>
</ul>
<h2>MyTVOnline 2 vs MyTVOnline 3</h2>
<p>MyTVOnline 3 ships on current Formuler boxes such as the Z11 range and is faster, with a cleaner guide and better Xtream support. Older boxes run MyTVOnline 2, which still works with Mojo4K but loads large playlists more slowly. If your box is stuck on version 2 and feels sluggish, it may be time to upgrade; compare models in our [[formuler-box|Formuler box guide]] and the [[formuler-z11|Formuler Z11 review]]. You can also install [[tivimate|TiviMate]] on Formuler boxes that run Android.</p>
""")

A("iptv-reseller", body_add="""
<h2>Reseller vs direct provider: how to compare</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Question</th><th>Direct provider</th><th>Typical reseller</th></tr></thead>
<tbody>
<tr><td>Who fixes channel problems?</td><td>The same team that runs the service</td><td>Passed up the chain, slower</td></tr>
<tr><td>Free trial?</td><td>Usually yes</td><td>Varies</td></tr>
<tr><td>Price stability</td><td>Set by the provider</td><td>Can change when credit costs change</td></tr>
<tr><td>If the upstream service closes</td><td>Provider is accountable</td><td>Reseller often disappears too</td></tr>
</tbody></table></div>
<h2>Reseller warning signs</h2>
<ul>
<li>Only lifetime or multi-year plans, with no monthly option.</li>
<li>Payment by gift card or crypto only.</li>
<li>No way to contact support other than a disposable chat account.</li>
<li>A "brand new" name every few months with the same channel list.</li>
</ul>
<p>Before buying any service, read our checklist for [[best-iptv-canada|the best IPTV in Canada]], see what real users say in [[iptv-reviews|IPTV reviews]], and test with a [[iptv-free-trial|free trial]]. Questions about Mojo4K itself are answered in the [[iptv-faq|IPTV FAQ]].</p>
""")

A("iptv-ufc", body_add="""
<h2>What happens on a UFC fight night</h2>
<ol class="howto">
<li>Early prelims start in the evening, usually around 6 p.m. Eastern.</li>
<li>Prelims follow around 8 p.m. Eastern on the main sports channels.</li>
<li>The main card starts around 10 p.m. Eastern (7 p.m. Pacific).</li>
<li>The main event typically begins between 11:30 p.m. and midnight Eastern.</li>
</ol>
<p>International cards in Europe, the Middle East or Australia can air in the afternoon or early morning in Canada, so check the guide the day before.</p>
<h2>Boxing and other combat sports</h2>
<p>Major boxing events, Bellator-style MMA cards and kickboxing are carried on the sports and PPV channels as rights allow. The approach is the same: favourite the event channel early, connect your device by Ethernet, and switch to the FHD feed if the 4K stream struggles at the peak minute. Our [[iptv-buffering-fix|buffering fixes]] cover router and app settings in detail. For the full sports line-up, see [[iptv-sports|IPTV for sports]], and for hockey and basketball nights read [[iptv-nba|NBA on IPTV]]. Hosting friends? A plan with two or more devices, explained on [[iptv-subscription|IPTV subscription plans]], lets you show the fight on more than one TV.</p>
""")

A("pluto-tv-iptv", body_add="""
<h2>Free legal streaming options in Canada compared</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Service</th><th>What it offers</th><th>Limits</th></tr></thead>
<tbody>
<tr><td>Pluto TV</td><td>Hundreds of themed FAST channels and on-demand titles</td><td>Ads, no major live sport, limited Canadian news</td></tr>
<tr><td>CBC Gem</td><td>CBC live stream, Canadian series and documentaries</td><td>Ads on free tier, CBC content only</td></tr>
<tr><td>Tubi, Plex free channels</td><td>Movies and FAST channels</td><td>Older catalogue, ads</td></tr>
<tr><td>Over-the-air antenna</td><td>Local CBC, CTV, Global, Radio-Canada in HD</td><td>Depends on distance to towers</td></tr>
</tbody></table></div>
<h2>Combining free and paid IPTV</h2>
<p>Many households keep Pluto TV or CBC Gem for background viewing and add a paid service for what free TV lacks: live NHL, NFL and UFC, full Canadian channels with a proper guide, and 4K. A paid IPTV app and Pluto TV can sit side by side on the same [[iptv-firestick|Fire TV Stick]] or [[iptv-android-tv|Google TV]]. If you're weighing the cost, our [[iptv-cost|IPTV price guide]] compares typical prices, and [[what-is-iptv|what is IPTV]] explains how both kinds of service work.</p>
""")

A("fr/iptv-legal", body_add="""
<h2>Ce qu’un abonné risque concrètement</h2>
<p>Au Canada, les recours des ayants droit visent surtout les vendeurs et les exploitants de services, pas les téléspectateurs. Cela ne veut pas dire que tout service est sans risque : un service sans droits peut disparaître du jour au lendemain, être bloqué par les fournisseurs Internet ou exposer vos données de paiement. Le vrai risque pour l’abonné est donc surtout financier et lié à la sécurité. Choisissez un forfait court, payez avec une méthode reconnue et testez d’abord avec l’[[iptv-free-trial|essai gratuit de 24 heures]].</p>
<h2>Comment choisir un service sérieux</h2>
<ul>
<li>Un essai gratuit avant tout paiement.</li>
<li>Des forfaits mensuels, pas seulement « à vie ».</li>
<li>Un soutien joignable en français, avec une vraie réponse.</li>
<li>Des informations claires sur les appareils et les applications compatibles.</li>
</ul>
<p>Pour comparer les fournisseurs, lisez notre guide du [[fr/meilleur-iptv|meilleur IPTV au Canada]] et la page [[fr/abonnement-iptv|abonnement IPTV]]. La version anglaise détaillée est ici : [[is-iptv-legal-canada|Is IPTV legal in Canada?]]</p>
""")

A("buy-iptv", body_add="""
<h2>Payment and activation, step by step</h2>
<ol class="howto">
<li>Request the free 24-hour trial and test it on your main TV during prime time.</li>
<li>Pick a plan length and the number of devices you need (1 to 5).</li>
<li>Pay the one-time amount in USD by the method shown on your invoice; PayPal is accepted.</li>
<li>Receive your login and setup guide by email, usually within 5 to 15 minutes.</li>
<li>Enter the login in your player app. 24/7 support helps by WhatsApp or email if anything is unclear.</li>
</ol>
<h2>Which plan length should you buy?</h2>
<p>If you've never used IPTV, start with one month after the trial so you can judge peak-time stability on your own internet connection. Once you're happy, the annual plan costs far less per month and includes IBO Player Pro for smart TVs. Compare all lengths and device counts on [[iptv-subscription|IPTV subscription plans]], see what a fair price looks like in [[iptv-cost|IPTV cost in Canada]], and read [[premium-iptv|what makes premium IPTV different]] before you decide.</p>
""")

A("fr/liste-m3u-iptv", body_add="""
<h2>M3U ou Xtream Codes : lequel choisir?</h2>
<p>Votre abonnement Mojo4K fonctionne avec les deux. Le lien M3U est universel : il fonctionne dans presque tous les lecteurs, y compris VLC. La connexion Xtream Codes (adresse du serveur, nom d’utilisateur et mot de passe) donne en général plus d’options : guide des programmes automatique, catégories de films et séries, et rattrapage. Si votre application propose Xtream, utilisez-la; gardez le lien M3U pour les lecteurs qui ne l’acceptent pas, comme certaines applications de télé intelligente.</p>
<h2>Protéger votre lien M3U</h2>
<ul>
<li>Ne publiez jamais votre lien sur un forum ou un groupe : il contient vos identifiants.</li>
<li>Évitez les sites « vérificateurs » inconnus qui demandent de coller votre lien.</li>
<li>Si vous pensez que votre lien a été partagé, demandez au soutien de réinitialiser vos identifiants.</li>
</ul>
<p>Pour choisir l’application où ajouter votre liste, consultez notre guide des [[fr/lecteur-iptv|lecteurs IPTV]]. Si la liste charge mais que l’image coupe, voyez [[fr/iptv-ne-fonctionne-plus|IPTV qui ne fonctionne plus]]. La version anglaise : [[iptv-m3u-playlist|IPTV M3U playlist]].</p>
""")

A("fr/iptv-ne-fonctionne-plus", body_add="""
<h2>Diagnostic rapide en 3 minutes</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Symptôme</th><th>Cause probable</th><th>Solution</th></tr></thead>
<tbody>
<tr><td>Toutes les chaînes figent</td><td>Wi-Fi faible ou réseau saturé</td><td>Câble Ethernet ou Wi-Fi 5 GHz, redémarrer le routeur</td></tr>
<tr><td>Une seule chaîne ne marche pas</td><td>Problème temporaire de la source</td><td>Essayer la version FHD ou HD de la chaîne</td></tr>
<tr><td>« Identifiants invalides »</td><td>Faute de frappe ou abonnement expiré</td><td>Vérifier l’adresse du serveur et la date d’expiration</td></tr>
<tr><td>Coupures seulement le soir</td><td>Congestion chez le fournisseur Internet</td><td>Tester un VPN ou contacter le soutien</td></tr>
</tbody></table></div>
<h2>Quand contacter le soutien</h2>
<p>Si le problème persiste après ces étapes, écrivez au soutien Mojo4K par WhatsApp ou courriel, 24 h sur 24, en français ou en anglais. Indiquez votre appareil, l’application utilisée et la chaîne concernée : la réponse sera beaucoup plus rapide. Pour vérifier votre liste, voyez [[fr/liste-m3u-iptv|liste M3U IPTV]], et pour changer d’application, notre guide des [[fr/lecteur-iptv|lecteurs IPTV]].</p>
""")

A("iptv-hisense-tv", body_add="""
<h2>Setting up IPTV on a Hisense VIDAA TV</h2>
<ol class="howto">
<li>Open the VIDAA app store and search for an IPTV player (availability varies by model and region).</li>
<li>Install the player and note the MAC address or device key it shows.</li>
<li>Add your Mojo4K M3U link on the player's website, or enter your Xtream login in the app if supported.</li>
<li>Restart the app and wait for channels and the guide to load.</li>
</ol>
<p>If no suitable player is available on your VIDAA TV, a [[iptv-firestick|Fire TV Stick]] or [[iptv-chromecast|Chromecast with Google TV]] plugged into HDMI gives you every major IPTV app for around $40 to $70.</p>
<h2>Sony and TCL: easier thanks to Google TV</h2>
<p>Most recent Sony Bravia and many TCL models run Google TV, which means apps like [[tivimate|TiviMate]] and [[iptv-smarters-pro|IPTV Smarters Pro]] install from the Play Store just as on a streaming box. TCL models running Roku are limited in the same way as Roku players; see [[iptv-roku|IPTV on Roku]]. For more smart TV apps, compare [[smart-tv-iptv-players|smart TV IPTV players]].</p>
""")

A("iptv-checker", body_add="""
<h2>What the results mean</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Result</th><th>Meaning</th><th>Next step</th></tr></thead>
<tbody>
<tr><td>Playlist loads, channels play</td><td>Account and link are fine</td><td>Any problem is in the device, app or network</td></tr>
<tr><td>Playlist loads, channels buffer</td><td>Network or peak-time congestion</td><td>Follow the buffering checklist</td></tr>
<tr><td>Playlist won't load at all</td><td>Expired account, typo or blocked server</td><td>Check expiry date, re-enter the link, contact support</td></tr>
<tr><td>"Account expired" or 403 error</td><td>Subscription ended or too many connections</td><td>Renew or close the stream on another device</td></tr>
</tbody></table></div>
<h2>Check before you buy, not just after</h2>
<p>The same checks work during a free trial. Run the playlist on your main TV during the evening peak, open a sports channel and a VOD title, and confirm the guide is filled. If everything passes, you can buy with confidence. Start with the [[iptv-free-trial|Mojo4K free trial]], use [[vlc-iptv|VLC]] as a neutral player, and if streams struggle, apply the [[iptv-buffering-fix|buffering fixes]].</p>
""")

A("iptv-web-player", body_add="""
<h2>Browser compatibility for IPTV streams</h2>
<ul>
<li><strong>Chrome and Edge:</strong> best support for HLS web players; 4K HEVC playback depends on your hardware.</li>
<li><strong>Safari:</strong> plays HLS natively on Mac, iPhone and iPad, often with the lowest CPU use.</li>
<li><strong>Firefox:</strong> works with most web players, but some HEVC channels won't decode.</li>
</ul>
<p>If a channel plays in VLC but not in the browser, the stream format is the problem, not your account.</p>
<h2>Web player vs app: which is better?</h2>
<p>A web player is handy on a work computer or a borrowed laptop where you can't install software. For daily viewing, a dedicated app is faster, has a proper guide and handles 4K better. On computers, install [[iptv-smarters-pro|IPTV Smarters Pro]] or use [[vlc-iptv|VLC]]; on TVs, use [[tivimate|TiviMate]] or a [[smart-tv-iptv-players|smart TV player]]. Our [[iptv-pc-mac|IPTV on PC and Mac guide]] walks through each option.</p>
""")

A("downloader-app-iptv", body_add="""
<h2>Downloader troubleshooting</h2>
<ul>
<li><strong>"Install unknown apps" missing:</strong> on newer Fire OS versions, enable Developer Options first by clicking the device name seven times under <strong>Settings → My Fire TV → About</strong>.</li>
<li><strong>Download fails:</strong> check the URL for typos and make sure you have at least 500 MB of free storage.</li>
<li><strong>App installed but won't open:</strong> the file may be for a different device type; download the Android TV or Fire TV version of the player.</li>
<li><strong>Low storage warnings:</strong> delete the installer file in Downloader after each install.</li>
</ul>
<h2>Do you even need Downloader?</h2>
<p>Not always. [[iptv-smarters-pro|IPTV Smarters Pro]] and several other players are available in the Amazon Appstore in Canada, and on Google TV devices most apps come from the Play Store. You'll mainly need Downloader for [[tivimate|TiviMate]] on Fire TV and for [[xciptv|XCIPTV]]. Full Fire TV setup is in our [[iptv-firestick|IPTV on Firestick guide]].</p>
""")

A("iptv-apple-tv", body_add="""
<h2>Which Apple TV model is best for IPTV?</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Model</th><th>IPTV verdict</th></tr></thead>
<tbody>
<tr><td>Apple TV 4K (3rd generation)</td><td>Best choice: fast, 4K HDR, Ethernet on the 128 GB model</td></tr>
<tr><td>Apple TV 4K (2nd generation)</td><td>Still excellent for IPTV</td></tr>
<tr><td>Apple TV 4K (1st generation)</td><td>Works, but slower with large playlists</td></tr>
<tr><td>Apple TV HD</td><td>Full HD only; fine for a bedroom TV</td></tr>
</tbody></table></div>
<p>Use Ethernet where possible: Apple TV 4K over a wired connection is one of the most stable IPTV setups available.</p>
<h2>Apple TV vs Fire TV vs Android TV for IPTV</h2>
<p>Apple TV has the most polished apps and no sideloading, but the best ones are paid and TiviMate isn't available. A [[iptv-firestick|Fire TV Stick]] is the cheapest route, and [[iptv-android-tv|Android TV or Google TV]] offers the widest app choice. If you already live in Apple's ecosystem, start with [[iplaytv-iptvx|iPlayTV or IPTVX]], or the free [[smarters-player-lite|Smarters Player Lite]] to test.</p>
""")

A("implayer", body_add="""
<h2>Troubleshooting IMPlayer</h2>
<ul>
<li><strong>EPG empty:</strong> open the playlist settings and refresh the guide, or add the XMLTV URL from your account manually.</li>
<li><strong>Channels slow to start:</strong> enable hardware decoding and disable "auto-select stream" if it keeps switching quality.</li>
<li><strong>Login error:</strong> check the server URL includes http:// and the port, with no spaces at the end.</li>
<li><strong>Playlist out of sync across devices:</strong> trigger a manual sync from the account menu (Premium).</li>
</ul>
<h2>Is IMPlayer right for you?</h2>
<p>Choose IMPlayer if you want the same app on an [[iptv-apple-tv|Apple TV]] in the living room and an Android TV or [[iptv-firestick|Fire TV Stick]] in the bedroom. If you only use Android devices, [[tivimate|TiviMate]] remains the reference for live TV. Compare all players in [[iptv-apps|the best IPTV apps]].</p>
""")

A("fr/abonnement-iptv", body_add="""
<h2>Combien d’appareils choisir?</h2>
<p>Chaque forfait peut couvrir de 1 à 5 appareils regardant en même temps. Vous pouvez installer l’application sur autant d’appareils que vous voulez, mais le nombre de connexions simultanées dépend du forfait. Pour un couple qui regarde souvent deux choses différentes le soir, 2 appareils suffisent; pour une famille avec des ados, 3 ou 4 appareils évitent les conflits pendant les matchs du Canadien.</p>
<h2>Ce qui est inclus avec chaque abonnement</h2>
<ul>
<li>Essai gratuit de 24 heures avant de payer, sans carte.</li>
<li>Identifiants par courriel en 5 à 15 minutes après le paiement.</li>
<li>Soutien 24/7 par WhatsApp et courriel, en français et en anglais.</li>
<li>Aucun contrat ni renouvellement automatique : vous renouvelez quand vous voulez.</li>
</ul>
<p>Pour l’installation, consultez notre guide des [[fr/lecteur-iptv|lecteurs IPTV]] et, pour les chaînes québécoises, la page [[fr/iptv-quebec|IPTV Québec]]. La version anglaise des forfaits : [[iptv-subscription|IPTV subscription]].</p>
""")
