# Enrichment for existing pages (Dec 2026 gap-fill): extra sections, FAQs, keyword targets,
# hreflang pairs and schema hints. Merged into the base page dicts by build.py.
BOOST = {
"iptv-canada": dict(
 kw=["iptv canada", "canada iptv", "canadian iptv", "iptv canadian", "iptv in canada", "iptv for canada", "iptv from canada", "iptv service canada", "iptv subscription canada", "iptv providers canada"],
 about=["IPTV", "Canada", "Cord cutting"],
 body_add="""
<h2>Canadian IPTV by need</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>If you want...</th><th>Read this</th></tr></thead>
<tbody>
<tr><td>To compare Canadian IPTV providers</td><td>[[iptv-providers|IPTV providers checklist]] and [[best-iptv-canada|best IPTV in Canada]]</td></tr>
<tr><td>To know what IPTV costs in Canada</td><td>[[iptv-cost|IPTV price guide]]</td></tr>
<tr><td>Hockey, NFL, NBA, UFC, F1 or soccer</td><td>[[iptv-sports|IPTV sports]], [[iptv-ufc|UFC]], [[iptv-nba|NBA]], [[iptv-f1|F1]], [[iptv-soccer|soccer]]</td></tr>
<tr><td>French-language TV</td><td>[[fr/iptv-quebec|IPTV Qu\u00e9bec (FR)]] and [[fr/meilleur-iptv|meilleur IPTV]]</td></tr>
<tr><td>Channels from the UK or Europe</td><td>[[international-iptv|international IPTV]]</td></tr>
<tr><td>Setup outside a big city</td><td>[[iptv-near-me|IPTV near me]]</td></tr>
</tbody></table></div>

<h2>Canadian IPTV vs telecom IPTV</h2>
<p>Bell, Telus, Rogers and Vid\u00e9otron all deliver TV over IP today, but their products are tied to an internet bundle, a rented box and often a term contract. An independent Canadian IPTV subscription like Mojo4K works over any ISP, on devices you already own, with month-to-month plans. The trade-off is that you choose and set up your own app, which our [[iptv-devices|device guides]] make a 10-minute job.</p>
""",
 faqs_add=[
  ("What is the best IPTV service in Canada?", "The best IPTV for Canada is stable at peak time on your ISP, carries every NHL team and French channels if you need them, and offers a trial. Mojo4K offers a free 24-hour trial so you can compare."),
  ("Do I need a Canadian IPTV provider or can I use any IPTV?", "Any IPTV works over the internet, but a provider with servers near Canada, Canadian channels and an Eastern-to-Pacific EPG gives a better experience."),
 ],
 related_add=["iptv-providers", "iptv-cost", "iptv-near-me"],
),
"best-iptv-canada": dict(
 alt="fr/meilleur-iptv",
 kw=["best iptv canada", "best iptv for canada", "best iptv in canada", "best iptv service canada", "best iptv provider canada", "best canadian iptv provider", "best iptv canada 2026", "best iptv 2026", "best iptv", "best iptv service", "best iptv services", "best iptv provider", "best iptv providers", "best iptv subscription", "top 10 iptv", "top 5 iptv", "top iptv", "the best iptv service", "iptv canada reviews"],
 body_add="""
<h2>Best IPTV in Canada by use case</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Need</th><th>What to look for</th><th>Guide</th></tr></thead>
<tbody>
<tr><td>Sports fans</td><td>Peak-time stability, every NHL team, PPV</td><td>[[iptv-sports|IPTV for sports]]</td></tr>
<tr><td>Movie and series lovers</td><td>Large, current VOD library with subtitles</td><td>[[iptv-vod|IPTV VOD]]</td></tr>
<tr><td>Qu\u00e9bec households</td><td>French channels and French support</td><td>[[fr/meilleur-iptv|Meilleur IPTV (FR)]]</td></tr>
<tr><td>Firestick owners</td><td>Works with TiviMate and Smarters</td><td>[[iptv-firestick|IPTV on Firestick]]</td></tr>
<tr><td>Smart TV only</td><td>IBO Player Pro or MAC-activated apps</td><td>[[smart-tv-iptv-players|Smart TV players]]</td></tr>
<tr><td>Tight budget</td><td>Yearly plan, no lifetime traps</td><td>[[iptv-cost|IPTV prices]]</td></tr>
<tr><td>Switching from another brand</td><td>Fair side-by-side trial</td><td>[[iptv-alternatives|IPTV alternatives]]</td></tr>
</tbody></table></div>

<h2>How we suggest reading \u201cbest IPTV 2026\u201d lists</h2>
<p>Rankings are a starting point. Before you trust one, check whether it discloses affiliate links, when it was last updated, and whether its reviewers mention specific devices and outages. Our guides to [[iptv-reviews|IPTV reviews]] and [[iptv-providers|choosing a provider]] go deeper.</p>
""",
 faqs_add=[
  ("What is the best IPTV in Canada for 2026?", "The one that passes a peak-time trial on your connection with the channels you watch. Mojo4K offers 4K streams, a full EPG, plans from $9 and a free 24-hour trial."),
  ("Which IPTV is best for Firestick in Canada?", "Any reliable provider used with TiviMate. Mojo4K works with TiviMate, IPTV Smarters and IMPlayer on every Fire TV model."),
 ],
 related_add=["iptv-providers", "iptv-alternatives", "fr/meilleur-iptv"],
),
"iptv-subscription": dict(
 alt="fr/abonnement-iptv", offers=True,
 kw=["iptv subscription", "ip tv subscription", "iptv subscribe", "iptv sub", "iptv plans", "iptv packages", "iptv premium subscription", "buy iptv subscription", "iptv price", "iptv subscription canada", "iptv smarters pro subscription"],
 body_add="""
<h2>Which plan length is right for you?</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Plan</th><th>Price (1 device)</th><th>Per month</th><th>Best for</th></tr></thead>
<tbody>
<tr><td>1 Month</td><td>$9</td><td>$9.00</td><td>Trying IPTV for a full month or a single event</td></tr>
<tr><td>3 Months</td><td>$29</td><td>$9.67</td><td>A season of one sport</td></tr>
<tr><td>6 Months</td><td>$39</td><td>$6.50</td><td>Most popular balance of price and flexibility</td></tr>
<tr><td>1 Year</td><td>$49</td><td>$4.08</td><td>Lowest price, plus free IBO Player Pro</td></tr>
</tbody></table></div>
<p>Compare with cable and other options in [[iptv-cost|how much IPTV costs]], and see [[buy-iptv|how to buy IPTV safely]].</p>

<h2>Is there an \u201cIPTV Smarters subscription\u201d?</h2>
<p>No. IPTV Smarters, TiviMate and similar apps are players. When a website sells an \u201cIPTV Smarters Pro subscription\u201d, it is selling a third-party IPTV service to use inside that app. A Mojo4K subscription works in [[iptv-smarters-pro|IPTV Smarters]] and every other major player.</p>
""",
 faqs_add=[
  ("Can I share my IPTV login with family in another house?", "IPTV sharing beyond your plan's device count usually leads to \u201cmax connections\u201d errors or a blocked account. Choose a plan for 2 to 5 devices instead."),
  ("Can I upgrade from 1 device to more devices later?", "Yes. Contact support and we'll move you to a plan with more simultaneous devices."),
  ("Do I need to buy a separate subscription for IPTV Smarters or TiviMate?", "No IPTV subscription is needed from the app makers. TiviMate Premium and some smart TV players charge for app features, which is separate from your Mojo4K channels."),
 ],
 related_add=["iptv-cost", "buy-iptv", "fr/abonnement-iptv"],
),
"iptv-free-trial": dict(
 kw=["free trial iptv", "iptv free trial", "trial iptv", "iptv trial", "iptv tester", "iptv test", "free iptv trial canada", "24 hour iptv trial"],
 body_add="""
<h2>Your trial checklist</h2>
<ol class="howto">
<li>Install the app you'll actually use on your main TV (see [[iptv-devices|device guides]]).</li>
<li>Open your five must-have channels, including your NHL team and one 4K channel.</li>
<li>Watch a live event in prime time for at least 30 minutes.</li>
<li>Check the EPG and try catch-up on a programme from earlier in the day.</li>
<li>Play two movies and a series episode from the [[iptv-vod|VOD library]].</li>
<li>Ask support a question and time the reply.</li>
</ol>
<p>Comparing with another service? Use the same app and device for both; our [[iptv-alternatives|side-by-side test]] explains how.</p>
""",
 faqs_add=[
  ("Can I test Mojo4K on more than one device during the trial?", "The trial covers one device at a time. Ask support if you'd like to test a second device afterwards."),
  ("What happens when the free trial ends?", "It simply stops. Nothing is charged. If you liked it, pick a plan and we'll send your full login."),
 ],
 related_add=["iptv-alternatives", "iptv-checker"],
),
"iptv-sports": dict(
 kw=["iptv sport", "iptv sports", "best iptv for sports", "iptv nhl", "iptv nfl", "iptv ufc", "iptv nba", "iptv f1", "iptv soccer", "iptv espn", "iptv premier league", "sportz iptv", "f1 iptv"],
 body_add="""
<h2>Sport-by-sport guides</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Sport</th><th>Guide</th><th>Key tip</th></tr></thead>
<tbody>
<tr><td>UFC, boxing &amp; PPV</td><td>[[iptv-ufc|UFC &amp; boxing on IPTV]]</td><td>Open the stream 15 minutes before the main card</td></tr>
<tr><td>Soccer</td><td>[[iptv-soccer|Premier League &amp; Champions League]]</td><td>Use catch-up for early kick-offs</td></tr>
<tr><td>Formula 1</td><td>[[iptv-f1|F1 on IPTV]]</td><td>Watch overnight races from the start next morning</td></tr>
<tr><td>Basketball</td><td>[[iptv-nba|NBA on IPTV]]</td><td>Multi-view for busy nights</td></tr>
<tr><td>Hockey</td><td>[[iptv-edmonton|Oilers]], [[iptv-quebec|Canadiens]] and every NHL team</td><td>Ethernet on playoff nights</td></tr>
</tbody></table></div>
<p>Live sports are the toughest test for any server; see [[iptv-server|why some IPTV never freezes]].</p>
""",
 faqs_add=[
  ("Which IPTV is best for sports in Canada?", "One that stays stable at peak time and carries every NHL team, NFL Sunday games, NBA, UFC PPV, F1 and soccer. Mojo4K includes all of them in every plan."),
 ],
 related_add=["iptv-ufc", "iptv-soccer", "iptv-f1", "iptv-nba"],
),
"4k-iptv": dict(
 kw=["4k iptv", "iptv 4k", "ip tv 4k", "4k ott iptv", "iptv 4k ott", "box iptv 4k", "iptv premium 4k", "8k iptv", "iptv 8k", "iptv8k", "iptv12k", "family 4k iptv", "myiptv 4k"],
 body_add="""
<h2>What about 8K IPTV?</h2>
<p>You'll see \u201c8K IPTV\u201d and even \u201c12K IPTV\u201d used as brand names, but almost no live TV is broadcast in 8K. An 8K stream would need roughly 50 to 100 Mbps per screen, and very few streaming devices decode it. For now, true 4K with HDR is the highest quality you can realistically watch on IPTV. Treat 8K labels as marketing, not a feature.</p>

<h2>Best 4K IPTV box options</h2>
<ul>
<li>[[iptv-firestick|Fire TV Stick 4K Max]]: cheapest reliable 4K option.</li>
<li>[[iptv-android-tv|Nvidia Shield TV Pro]]: best 4K performance and upscaling.</li>
<li>[[formuler-box|Formuler Z11 Pro Max]] and [[iptv-box-brands|Ugoos AM7]]: 4K with a cable-box feel.</li>
<li>Apple TV 4K with [[iplaytv-iptvx|iPlayTV or IPTVX]].</li>
</ul>
""",
 faqs_add=[
  ("Is 8K IPTV real?", "Not in any meaningful way. Live channels aren't broadcast in 8K, so \u201c8K IPTV\u201d is a marketing label. True 4K is the current maximum."),
  ("What is the best 4K IPTV box?", "The Nvidia Shield TV Pro for performance, the Fire TV Stick 4K Max for value, and the Formuler Z11 Pro Max for a cable-box style experience."),
 ],
 related_add=["premium-iptv", "formuler-box", "iptv-box-brands"],
),
"iptv-quebec": dict(
 kw=["iptv qu\u00e9bec", "iptv quebec", "iptv montreal", "iptv rive nord", "iptv laval", "iptv gatineau"],
 body_add="""
<h2>IPTV across Qu\u00e9bec's regions</h2>
<p>Whether you're on Montr\u00e9al's Rive-Nord or Rive-Sud, in Laval, Qu\u00e9bec City, Gatineau, Sherbrooke, Trois-Rivi\u00e8res or Saguenay, IPTV only needs a stable internet connection. Vid\u00e9otron, Bell, Cogeco and Fizz speeds of 25 Mbps or more handle 4K easily. In rural areas on fixed wireless or Starlink, Full HD is the safer default.</p>
<p>Prefer to read in French? See [[fr/meilleur-iptv|meilleur IPTV au Qu\u00e9bec]], [[fr/abonnement-iptv|abonnement IPTV]] and [[fr/lecteur-iptv|lecteur IPTV]].</p>
""",
 faqs_add=[("Does IPTV work on the Rive-Nord and in Laval?", "Yes. IPTV works anywhere in Qu\u00e9bec with a stable internet connection of 25 Mbps or more for 4K.")],
 related_add=["fr/meilleur-iptv", "fr/abonnement-iptv"],
),
"fr/iptv-quebec": dict(
 kw=["iptv qu\u00e9bec", "iptv quebec", "iptv rive nord", "iptv montr\u00e9al", "abonnement iptv qu\u00e9bec"],
 body_add="""
<h2>IPTV sur la Rive-Nord, à Laval et en région</h2>
<p>Que vous soyez sur la Rive-Nord (Terrebonne, Blainville, Saint-Jérôme, Repentigny), à Laval, sur la Rive-Sud, à Québec, à Gatineau ou en région, l’IPTV fonctionne dès que votre connexion est stable. Avec Vidéotron, Bell, Cogeco ou Fizz à 25 Mbit/s ou plus, la 4K passe sans problème. En zone rurale, sur Starlink ou sans-fil fixe, la Full HD est un bon choix.</p>

<h2>Nos autres guides en français</h2>
<ul>
<li>[[fr/meilleur-iptv|Meilleur IPTV au Québec : comment choisir]]</li>
<li>[[fr/abonnement-iptv|Abonnement IPTV : prix et forfaits]]</li>
<li>[[fr/lecteur-iptv|Quel lecteur IPTV choisir selon votre appareil]]</li>
<li>[[fr/liste-m3u-iptv|Liste M3U IPTV : mode d’emploi]]</li>
<li>[[fr/iptv-ne-fonctionne-plus|IPTV qui coupe ou ne fonctionne plus]]</li>
<li>[[fr/iptv-legal|L’IPTV est-il légal au Canada?]]</li>
</ul>
""",
 faqs_add=[("L’IPTV fonctionne-t-il sur la Rive-Nord?", "Oui. L’IPTV fonctionne partout au Québec avec une connexion stable; comptez 25 Mbit/s pour la 4K.")],
 related_add=["fr/meilleur-iptv", "fr/abonnement-iptv", "fr/lecteur-iptv"],
),
"iptv-edmonton": dict(
 kw=["iptv in edmonton", "iptv edmonton", "edmonton iptv", "oilers iptv", "iptv alberta", "iptv calgary"],
 body_add="""
<h2>Edmonton internet and IPTV</h2>
<p>Most Edmonton homes are on Telus PureFibre or Rogers (formerly Shaw) cable, both of which comfortably exceed the 25 Mbps needed for 4K. If you're in an acreage outside the city on fixed wireless or Starlink, choose Full HD channels on game nights. Calgary, Red Deer and the rest of Alberta follow the same rules; see [[iptv-near-me|IPTV anywhere in Canada]].</p>
""",
 faqs_add=[("Can I watch Oilers games on IPTV in Edmonton?", "Yes. Mojo4K includes NHL coverage for every team, including regional Oilers broadcasts, subject to the EPG for each game.")],
 related_add=["iptv-near-me"],
),
"iptv-devices": dict(
 kw=["iptv devices", "iptv device", "iptv smart tv", "iptv receiver", "iptv mobile", "iptv ps5"],
 children_add=["iptv-chromecast", "iptv-hisense-tv", "formuler-box", "iptv-box-brands"],
 body_add="""
<h2>More device guides</h2>
<ul>
<li>[[iptv-chromecast|Chromecast &amp; Google TV]]: install apps on Google TV or cast to older Chromecasts.</li>
<li>[[iptv-hisense-tv|Hisense (VIDAA), Sony &amp; TCL TVs]]: IPTV by TV operating system.</li>
<li>[[formuler-box|Formuler boxes compared]]: Z11, Z10, Z8, ZX and Nano.</li>
<li>[[iptv-box-brands|BuzzTV, Dreamlink, TVIP, Ugoos and more]]: set-top boxes compared.</li>
</ul>

<h2>Game consoles and phones</h2>
<p>PlayStation 5 and Xbox have no full IPTV player, so plug a Fire TV Stick into the same TV instead. On phones and tablets, use IPTV Smarters on Android or iPlayTV, IPTVX or Smarters Player Lite on iPhone. Over mobile data, Full HD uses roughly 3 to 7 GB per hour, so stick to Wi-Fi where you can. 5G home internet works well for IPTV when the signal is strong; test at peak time before relying on it for 4K.</p>
""",
 faqs_add=[("Can I watch IPTV on PS5 or Xbox?", "Not with a proper IPTV player. A Fire TV Stick or Google TV device plugged into the same TV is the best option.")],
 related_add=["iptv-chromecast", "formuler-box", "iptv-box-brands"],
),
"iptv-firestick": dict(
 kw=["iptv firestick", "iptv fire stick", "fire stick iptv", "firestick iptv", "amazon fire stick iptv", "amazon fire tv stick iptv", "fire tv iptv", "fire tv stick iptv", "iptv for firestick", "best iptv for firestick", "iptv firestick reddit", "firestick iptv reddit", "iptv on firestick reddit", "iptv stick", "iptv amazon stick", "iptv amazon", "ip tv amazon", "amazon iptv box", "iptv box amazon", "iptv amazon tv", "cle amazon iptv", "iptv sur fire stick", "smart iptv firestick", "smart iptv fire stick"],
 body_add="""
<h2>Which Fire TV device should you buy?</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Device</th><th>Resolution</th><th>IPTV verdict</th></tr></thead>
<tbody>
<tr><td>Fire TV Stick 4K Max</td><td>4K, Wi-Fi 6E</td><td>Best choice for IPTV</td></tr>
<tr><td>Fire TV Stick 4K</td><td>4K</td><td>Good</td></tr>
<tr><td>Fire TV Stick / Lite</td><td>1080p</td><td>Fine for HD, slower menus</td></tr>
<tr><td>Fire TV Cube</td><td>4K, Ethernet port</td><td>Excellent, wired connection</td></tr>
</tbody></table></div>
<p>Amazon's \u201cIPTV box\u201d listings are usually third-party products. Buy the Fire TV device from a trusted retailer and add your own subscription. See [[buy-iptv|how to buy IPTV safely]].</p>

<h2>Best IPTV app for Firestick</h2>
<p>[[tivimate|TiviMate]] is the favourite for its guide; [[iptv-smarters-pro|IPTV Smarters]] is best for movies and series; [[xciptv|XCIPTV]] and [[android-iptv-players|Lxtream]] are lighter on older sticks. Use [[downloader-app-iptv|Downloader]] for apps that aren't in the Appstore.</p>

<h2>What Reddit says about IPTV on Firestick</h2>
<p>The recurring advice in Firestick threads is consistent: use the 4K Max, add an Ethernet adapter for sports, avoid \u201cmodded\u201d APKs and pick TiviMate. We agree. More in [[iptv-reddit|IPTV Reddit advice]].</p>
""",
 faqs_add=[
  ("What is the best IPTV for Firestick?", "Any reliable provider used with TiviMate on a Fire TV Stick 4K Max. Mojo4K works with every Fire TV model and offers a 24-hour trial."),
  ("Do I need an Amazon IPTV box?", "No. A regular Fire TV Stick is all you need. Third-party \u201cIPTV boxes\u201d on Amazon often bundle an unknown service."),
 ],
 related_add=["downloader-app-iptv", "android-iptv-players"],
),
"iptv-box": dict(
 kw=["iptv box", "ip tv box", "box iptv", "iptv with box", "best iptv box", "iptv box android", "box android iptv", "iptv android tv box", "best android box for iptv", "best android tv box for iptv", "iptv box price", "ip box tv", "tv ip box", "iptv set top box", "iptv smart box", "meilleur box iptv", "tv box iptv", "box tv iptv"],
 body_add="""
<h2>IPTV box prices in Canada</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Type</th><th>Approx. price (CAD)</th><th>Examples</th></tr></thead>
<tbody>
<tr><td>Streaming stick</td><td>$40 to $90</td><td>Fire TV Stick 4K Max, Onn 4K</td></tr>
<tr><td>Google TV / Android TV box</td><td>$60 to $150</td><td>Google TV Streamer, Homatics, Mi Box</td></tr>
<tr><td>Dedicated IPTV box</td><td>$150 to $300</td><td>Formuler Z11, BuzzTV, Dreamlink, TVIP, MAG 524</td></tr>
<tr><td>High-end media player</td><td>$250 to $350</td><td>Nvidia Shield TV Pro, Ugoos AM7</td></tr>
</tbody></table></div>
<p>Prices are approximate and vary by retailer and sales. Model-by-model comparisons: [[formuler-box|Formuler]], [[iptv-box-brands|BuzzTV, Dreamlink, TVIP and Ugoos]], [[mag-box-iptv|MAG]].</p>

<h2>IPTV with box vs IPTV without box</h2>
<p>You don't need a box if your TV runs Google TV or has good IPTV apps. A box makes sense for older smart TVs, Roku TVs, Hisense VIDAA TVs and anyone who wants a faster guide and a cable-style remote. Avoid boxes sold \u201cwith IPTV included\u201d; see [[buy-iptv|buying IPTV safely]].</p>
""",
 faqs_add=[
  ("What is the best Android TV box for IPTV?", "Nvidia Shield TV Pro for performance, Ugoos AM7 for high-end features, and Onn 4K or a Fire TV Stick 4K Max for value."),
  ("How much does an IPTV box cost in Canada?", "From about $40 for a streaming stick to $300 or more for a high-end box. Most people are well served by a $60 to $90 device."),
 ],
 related_add=["formuler-box", "iptv-box-brands"],
),
"formuler-z11": dict(
 kw=["formuler z11", "formuler z11 pro", "formuler z11 pro max", "formuler z11 pro max iptv", "box formuler", "formuler"],
 body_add="""
<h2>Z11 Pro Max vs other Formuler models</h2>
<p>The Z11 Pro Max is Formuler's flagship. If you're choosing between it and the Z11 Pro, Z10 Pro Max or older Z8, see our [[formuler-box|Formuler box comparison]]. For a full walkthrough of the built-in app, read [[mytvonline|MyTVOnline 3 setup]].</p>
""",
 faqs_add=[("Is the Formuler Z11 Pro Max worth it over the Z11 Pro?", "If you use 4K, record to USB or keep many apps installed, the extra RAM and storage of the Pro Max are worth it. For HD and Full HD, the Z11 Pro is enough.")],
 related_add=["formuler-box", "mytvonline"],
),
"mag-box-iptv": dict(
 kw=["mag box", "mag iptv", "mag iptv box", "mag iptv boxes", "mag tv box", "tv box mag", "mag 254", "mag 322", "mag 524", "mag 250", "mag 256", "mag 324", "mag 410", "mag 420w1", "mag 424", "mag 424w3", "mag 425a", "mag 524w3", "mag322w1", "mag box 322", "mag box 4k", "infomir", "infomir mag", "infomir mag 254", "infomir mag 322", "infomir mag 524", "im infomir", "infomir iptv"],
 body_add="""
<h2>MAG model compatibility</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Model</th><th>Max resolution</th><th>Status</th></tr></thead>
<tbody>
<tr><td>MAG 524 / 524w3</td><td>4K HDR</td><td>Current, recommended</td></tr>
<tr><td>MAG 520 / 522</td><td>4K</td><td>Good</td></tr>
<tr><td>MAG 424 / 424w3 / 425A</td><td>4K</td><td>Good</td></tr>
<tr><td>MAG 420w1 / 410</td><td>4K</td><td>Older, works</td></tr>
<tr><td>MAG 322 / 322w1 / 324</td><td>1080p</td><td>Fine for Full HD</td></tr>
<tr><td>MAG 254 / 256 / 250</td><td>1080p</td><td>Legacy, slow menus</td></tr>
</tbody></table></div>
<p>All MAG boxes use a portal URL with your MAC address as the login. Send us the MAC printed on the box label. No MAG box? [[stbemu-pro|STBEmu]] and Smart STB emulate one; TVIP boxes also support portals (see [[iptv-box-brands|TVIP]]).</p>
""",
 faqs_add=[("Is the MAG 254 still good for IPTV?", "It works for HD and Full HD but feels slow by today's standards. The MAG 524 is a big upgrade, especially for 4K.")],
 related_add=["iptv-box-brands"],
),
"iptv-samsung-tv": dict(
 kw=["iptv samsung tv", "iptv for samsung tv", "iptv samsung", "ip tv samsung", "iptv samsung smart tv", "iptv samsung tizen", "samsung tizen iptv", "iptv tizen", "iptv sur samsung", "iptv sur tv samsung", "samsung iptv smarters", "iptv smarters samsung tv", "smart iptv samsung", "tivimate samsung", "tivimate samsung tv"],
 body_add="""
<h2>IPTV Smarters and TiviMate on Samsung?</h2>
<p>TiviMate isn't available on Samsung TVs. IPTV Smarters availability on Tizen varies by model year and region, and many owners can't find it. The dependable choices are IBO Player Pro (free for a year with Mojo4K's yearly plan), SET IPTV, Smart IPTV, Duplecast and Flix IPTV. Compare them in [[smart-tv-iptv-players|smart TV IPTV players]]. If your Samsung is older than about 2018 or feels slow, a [[iptv-firestick|Fire TV Stick 4K]] is the better fix.</p>
""",
 faqs_add=[("Can I install TiviMate on a Samsung TV?", "No. TiviMate is Android-only. Use IBO Player Pro, SET IPTV or Smart IPTV on Samsung, or plug in a Fire TV Stick to use TiviMate.")],
 related_add=["smart-tv-iptv-players", "iptv-hisense-tv"],
),
"iptv-lg-tv": dict(
 kw=["iptv lg", "iptv lg tv", "iptv lg smart", "iptv for lg webos", "iptv lg webos", "webos iptv", "tivimate lg", "iptv smarters lg", "iptv smarters lg tv"],
 body_add="""
<h2>Best LG webOS IPTV apps in 2026</h2>
<p>On LG TVs, IBO Player Pro, Smart IPTV, SET IPTV, Duplecast and Flix IPTV are the most reliable choices; see [[smart-tv-iptv-players|smart TV IPTV players compared]]. TiviMate isn't available on webOS, and IPTV Smarters appears only on some models. LG Channels also offers free, legal live channels built in (see [[pluto-tv-iptv|free legal IPTV]]).</p>
""",
 faqs_add=[("Does TiviMate work on LG TVs?", "No. TiviMate only runs on Android devices. On LG, use IBO Player Pro or Smart IPTV, or add a Fire TV Stick.")],
 related_add=["smart-tv-iptv-players"],
),
"iptv-apple-tv": dict(
 kw=["iptv apple tv", "iptv apple", "iptv iphone", "iptv ipad", "iptv sur iphone", "iptv sur apple tv", "iptv on apple tv 4k", "iptv apple tv 4k", "tivimate apple tv", "iptv smarters apple tv", "tivimate companion iphone", "atlas pro ontv iphone"],
 body_add="""
<h2>Apple app deep dives</h2>
<p>Choosing between the top Apple players? Read [[iplaytv-iptvx|iPlayTV vs IPTVX]] and [[smarters-player-lite|Smarters Player Lite]]. TiviMate doesn't exist on Apple TV; the \u201cTiviMate Companion\u201d app on iPhone only manages a TiviMate Premium account for Android devices, it doesn't play channels.</p>
""",
 faqs_add=[("What is the TiviMate Companion app on iPhone?", "It's used to buy and manage TiviMate Premium for Android TV devices. It doesn't play IPTV on the iPhone itself.")],
 related_add=["iplaytv-iptvx", "smarters-player-lite"],
),
"iptv-roku": dict(
 kw=["iptv roku", "iptv roku tv", "iptv on roku tv", "roku tv iptv", "roku express iptv", "tivimate roku", "iptv smarters roku", "iptv smarters roku tv"],
 body_add="""
<h2>Roku workarounds that actually work</h2>
<ul>
<li><strong>Add a stick:</strong> plug a Fire TV Stick or Google TV device into another HDMI port. Cheapest reliable fix.</li>
<li><strong>Plex:</strong> add your M3U to a Plex server and watch in the Roku Plex app (see [[plex-iptv|Plex IPTV]]).</li>
<li><strong>Screen mirroring:</strong> works from Android phones, but quality and stability are poor for sports.</li>
<li><strong>Free channels:</strong> Roku Channel and Pluto TV are built in (see [[pluto-tv-iptv|free legal IPTV]]).</li>
</ul>
<p>TiviMate and IPTV Smarters are not available on Roku.</p>
""",
 faqs_add=[("Can I get TiviMate or IPTV Smarters on Roku?", "No. Neither app is available for Roku. Add a Fire TV Stick or use Plex as a workaround.")],
 related_add=["pluto-tv-iptv"],
),
"iptv-pc-mac": dict(
 kw=["iptv pc", "iptv player pc", "ip tv pc", "iptv laptop", "iptv macbook", "mac iptv", "iptv sur pc", "iptv pour pc", "iptv sur mac", "iptv smarters pro pc", "smarters pro pc", "iptv smarter pc", "tivimate pc", "tivimate for pc", "tivimate mac", "m3u player pc", "myiptv player"],
 body_add="""
<h2>TiviMate on PC or Mac?</h2>
<p>TiviMate has no Windows or macOS version. Emulators can run it, but they're clunky. On Windows, use IPTV Smarters, VLC or the free MyIPTV Player; on Mac, IPTV Smarters, VLC or IPTVX. For a browser-only option, see [[iptv-web-player|IPTV web players]].</p>
""",
 faqs_add=[("Is there TiviMate for PC?", "No official version exists. Use IPTV Smarters, VLC or MyIPTV Player on Windows, or IPTVX on Mac.")],
 related_add=["iptv-web-player", "iplaytv-iptvx"],
),
"iptv-android-tv": dict(
 kw=["iptv android tv", "iptv android", "iptv nvidia shield", "nvidia shield iptv", "iptv google tv", "smart iptv android tv", "tivimate android tv", "iptv sony", "lxtream android tv", "iptv smasters android tv"],
 body_add="""
<h2>Google TV devices and TVs</h2>
<p>Chromecast with Google TV, the Google TV Streamer and Sony, TCL and Hisense Google TV models all run the same apps covered here. See [[iptv-chromecast|IPTV on Chromecast]] and [[iptv-hisense-tv|Hisense, Sony and TCL TVs]]. Looking beyond TiviMate? Try [[android-iptv-players|OTT Navigator, Lxtream and other Android players]].</p>
""",
 faqs_add=[("Does IPTV work on Sony Bravia TVs?", "Yes. Sony TVs run Google TV or Android TV, so TiviMate, IMPlayer and IPTV Smarters install directly from Google Play.")],
 related_add=["iptv-chromecast", "android-iptv-players"],
),
"iptv-apps": dict(
 alt="fr/lecteur-iptv",
 kw=["iptv player", "iptv app", "iptvapp", "best iptv app", "best iptv apps", "iptv media player", "iptv viewer", "live tv player", "ip player", "smart iptv player", "android iptv player", "iptv online player"],
 children_add=["smarters-player-lite", "mytvonline", "iplaytv-iptvx", "smart-tv-iptv-players", "android-iptv-players", "iptv-web-player", "downloader-app-iptv"],
 body_add="""
<h2>More player guides</h2>
<ul>
<li>[[smarters-player-lite|Smarters Player Lite]]: the Apple-friendly Smarters app.</li>
<li>[[mytvonline|MyTVOnline 3]]: Formuler's built-in player.</li>
<li>[[iplaytv-iptvx|iPlayTV vs IPTVX]]: best Apple TV players.</li>
<li>[[smart-tv-iptv-players|IBO Player Pro, SET IPTV, SmartOne, Duplecast]]: Samsung and LG players.</li>
<li>[[android-iptv-players|OTT Navigator, Lxtream, Perfect Player]]: Android alternatives.</li>
<li>[[iptv-web-player|IPTV web player]]: watch in a browser.</li>
<li>[[downloader-app-iptv|Downloader]]: install players on Firestick safely.</li>
</ul>
""",
 related_add=["android-iptv-players", "smart-tv-iptv-players", "fr/lecteur-iptv"],
),
"tivimate": dict(
 app=dict(name="TiviMate IPTV Player", os="Android TV, Fire OS", free=True),
 kw=["tivimate", "tivi mate", "tivimate iptv", "tivimate iptv player", "tivimate player", "tivimate premium", "tivimate premium cost", "tivimate premium price", "tivimate premium subscription", "tivimate premium account", "tivimate account", "tivimate account premium", "tivimate pro", "tivimate price", "tivimate subscription", "tivimate firestick", "tivimate for firestick", "tivimate on firestick", "firestick tivimate", "tivimate premium firestick", "tivimate m3u", "tivimate com", "tivimate website", "tivimate reddit", "reddit tivimate", "iptv tivimate", "tivimate chromecast", "tivimate roku", "tivimate apple tv", "tivimate samsung", "tivimate lg", "tivimate pc", "tivimate premium prix", "troypoint tivimate"],
 body_add="""
<h2>TiviMate Premium price and account</h2>
<p>TiviMate Premium is sold by the developer through the TiviMate Companion app on Android phones and iPhone, either as a yearly subscription or a one-time lifetime licence. One Premium account can be activated on several devices. Prices change, so check the Companion app for the current cost, and only buy from the developer: \u201cTiviMate premium accounts\u201d sold elsewhere are often shared logins that get revoked.</p>

<h2>Where TiviMate is (and isn't) available</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Device</th><th>TiviMate?</th><th>Alternative</th></tr></thead>
<tbody>
<tr><td>Fire TV, Android TV, Google TV</td><td>Yes</td><td>-</td></tr>
<tr><td>Chromecast with Google TV</td><td>Yes</td><td>-</td></tr>
<tr><td>Apple TV, iPhone</td><td>No</td><td>[[iplaytv-iptvx|iPlayTV, IPTVX]]</td></tr>
<tr><td>Samsung, LG</td><td>No</td><td>[[smart-tv-iptv-players|IBO Player Pro]]</td></tr>
<tr><td>Roku</td><td>No</td><td>Add a Fire TV Stick</td></tr>
<tr><td>Windows, Mac</td><td>No</td><td>IPTV Smarters, VLC</td></tr>
</tbody></table></div>
<p>Note: the official TiviMate website and app never sell channels. \u201cTiviMate IPTV\u201d subscriptions are third-party services.</p>
""",
 faqs_add=[
  ("How much is TiviMate Premium?", "It's sold as a yearly subscription or a lifetime licence through the TiviMate Companion app. Check the app for current pricing, as it changes."),
  ("Can I use TiviMate on Samsung, Apple TV or Roku?", "No. TiviMate is Android-only. Use IBO Player Pro on Samsung and LG, iPlayTV on Apple TV, or add a Fire TV Stick."),
 ],
 related_add=["iplaytv-iptvx", "android-iptv-players"],
),
"iptv-smarters-pro": dict(
 app=dict(name="IPTV Smarters Pro", os="Android, iOS, Windows, macOS, Fire OS", free=True),
 kw=["iptv smarters pro", "ip tv smarters pro", "iptv smarters", "smarters pro", "smarterspro", "iptvsmarterspro", "iptv smarter", "iptv smarter pro", "ip tv smarter pro", "ip tv smarters", "ip smarters pro", "ip smarter pro", "smarters iptv pro", "smarters pro iptv", "iptv smart pro", "ip tv smart pro", "smarter player pro", "smarters player", "smarters player pro", "iptv smarters player", "smarters tv", "smarterstv", "tv smarters", "tv smarters pro", "smarters pro tv", "smarters tv pro", "iptv smarters pro android", "iptv smarters android", "iptv smarters pro firestick", "smarters pro firestick", "smarters iptv firestick", "iptv smarters pro pc", "iptv smarters pro free", "iptv smarters com", "iptv smarters customer service", "iptv smasters pro", "iptv smasters", "iptv smasters firestick", "iptv smasters samsung tv", "iptv smasters pro price", "iptv smasters subscription", "iptv smasters reddit", "iptv smarters downloader", "iptv smasters pro mac", "iptv smasters iphone"],
 body_add="""
<h2>IPTV Smarters on every device</h2>
<div class="table-wrap"><table class="table">
<thead><tr><th>Device</th><th>Available?</th><th>How</th></tr></thead>
<tbody>
<tr><td>Android phone / tablet</td><td>Yes</td><td>Google Play (availability varies) or official site</td></tr>
<tr><td>Firestick / Fire TV</td><td>Yes</td><td>[[downloader-app-iptv|Downloader]] with the official URL</td></tr>
<tr><td>Android TV / Google TV</td><td>Yes</td><td>Google Play or official site</td></tr>
<tr><td>iPhone, iPad, Apple TV</td><td>Yes</td><td>App Store; see [[smarters-player-lite|Smarters Player Lite]]</td></tr>
<tr><td>Windows / Mac</td><td>Yes</td><td>Official site downloads</td></tr>
<tr><td>Samsung / LG</td><td>Some models</td><td>Otherwise use [[smart-tv-iptv-players|IBO Player Pro]]</td></tr>
<tr><td>Roku</td><td>No</td><td>Add a Fire TV Stick</td></tr>
</tbody></table></div>

<h2>\u201cIPTV Smasters\u201d and other spellings</h2>
<p>Searches for \u201cIPTV Smasters\u201d, \u201cIPTV Smarter\u201d or \u201cSmarterspro\u201d all mean the same app. Whether you're looking for IPTV Smasters Pro for PC, Mac, Firestick, Samsung TV, LG TV, Roku, Apple TV or iPhone, the device table above applies. Watch out for lookalike apps with similar names in app stores; check the developer name before installing.</p>

<h2>IPTV Smarters Pro not found on Google Play or not working on Samsung?</h2>
<p>Store listings come and go. If you can't find it, install from the official website via Downloader, or use TiviMate or IMPlayer instead. On Samsung TVs where it's missing or doesn't load, switch to IBO Player Pro or Smart IPTV.</p>
""",
 faqs_add=[
  ("Does IPTV Smarters have customer service for channels?", "IPTV Smarters only supports the app. For channels, login and buffering issues, contact your IPTV provider. Mojo4K support is available 24/7 on WhatsApp."),
  ("Why can't I find IPTV Smarters Pro on Google Play?", "Listings change over time and by region. Download it from the official website, or use TiviMate or IMPlayer."),
 ],
 related_add=["smarters-player-lite", "downloader-app-iptv"],
),
"implayer": dict(
 app=dict(name="IMPlayer", os="Android TV, Fire OS, iOS, tvOS", free=True),
 kw=["implayer", "implayer premium", "implayer tv", "implayer iptv", "implayer apple tv"],
 body_add="""
<h2>One app for Android TV and Apple TV</h2>
<p>IMPlayer is free to use with basic features; Premium unlocks extras such as multiple playlists, multi-view and cloud sync across devices. Check the app for the current offer. Its biggest advantage is that it runs on both Android TV and Apple TV, so households with mixed devices get the same interface everywhere. Compare with [[iplaytv-iptvx|iPlayTV and IPTVX]] on Apple and [[tivimate|TiviMate]] on Android.</p>
""",
 faqs_add=[("What does IMPlayer Premium add?", "Premium features such as multiple playlists, multi-view and sync across devices. Check the app for the current list and price.")],
 related_add=["iplaytv-iptvx"],
),
"xciptv": dict(
 app=dict(name="XCIPTV Player", os="Android, Fire OS", free=True),
 kw=["xciptv", "xc iptv", "xciptv firestick", "xciptv for firestick", "xciptv pro", "xciptv tv", "xciptv player"],
 body_add="""
<h2>XCIPTV vs other lightweight players</h2>
<p>XCIPTV is a good fit for older Fire TV Sticks and budget Android boxes. If it doesn't suit you, Lxtream and Perfect Player are equally light; see [[android-iptv-players|Android IPTV players]]. For installing on Fire TV, follow [[downloader-app-iptv|our Downloader guide]], and be careful with \u201cXCIPTV Pro\u201d builds from unofficial sources.</p>
""",
 faqs_add=[("Is there an XCIPTV Pro version?", "Unofficial \u201cPro\u201d builds circulate online and may be modified. Use the official XCIPTV release only.")],
 related_add=["android-iptv-players", "downloader-app-iptv"],
),
"stbemu-pro": dict(
 app=dict(name="STBEmu", os="Android, Fire OS", free=True),
 kw=["stbemu pro", "stb emu pro", "stbemu", "stbemu iptv", "iptv stbemu", "stbemu 4k", "stbemu pro firestick", "iptv stb", "smart stb tv"],
 body_add="""
<h2>STBEmu alternatives for portal logins</h2>
<p>On Samsung and LG TVs, Smart STB does a similar job (see [[smart-tv-iptv-players|smart TV players]]). OTT Navigator also supports some portal logins on Android. If you want real hardware, a [[mag-box-iptv|MAG box]] or [[iptv-box-brands|TVIP box]] is the native option. Most people find an Xtream Codes login in TiviMate simpler than any portal setup.</p>
""",
 faqs_add=[("Is there an STBEmu for Samsung TVs?", "No, but Smart STB offers MAG-style portal support on Samsung and LG TVs.")],
 related_add=["smart-tv-iptv-players", "iptv-box-brands"],
),
"smart-iptv": dict(
 kw=["smart iptv", "siptv", "sip tv", "my sip tv", "my siptv", "siptv list", "siptv my list", "smart iptv my list", "smart iptv list", "smart iptv m3u", "smart iptv com", "smart iptv premium", "smart iptv pc", "smart iptv mac", "smart iptv sony", "smart iptv android tv"],
 body_add="""
<h2>Smart IPTV \u201cMy List\u201d explained</h2>
<p>Smart IPTV stores your playlist on its server, linked to your TV's MAC address. The \u201cMy List\u201d page on the official siptv.app site is where you upload or update your M3U link and EPG for that MAC. If you change provider, upload the new link the same way and restart the app. Prefer an Xtream Codes login or nicer VOD? Compare [[smart-tv-iptv-players|IBO Player Pro, SET IPTV and others]].</p>
""",
 faqs_add=[("How do I update my playlist in Smart IPTV?", "Go to the official Smart IPTV website, open the My List page, enter your TV's MAC address and upload the new M3U link, then restart the app.")],
 related_add=["smart-tv-iptv-players"],
),
"flix-iptv": dict(
 kw=["flix iptv", "flixiptv", "flix ip tv", "flix iptv player", "flixtv iptv"],
 body_add="""
<h2>Flix IPTV alternatives</h2>
<p>Flix IPTV is known for customisable themes and a good EPG. If its activation fee or interface doesn't suit you, IBO Player Pro, SET IPTV and Duplecast work the same way; see [[smart-tv-iptv-players|smart TV IPTV players compared]].</p>
""",
 faqs_add=[("Can I move my Flix IPTV activation to a new TV?", "Activation is tied to the TV's MAC address, so a new TV normally needs a new activation from the developer. Your Mojo4K login works on the new TV straight away.")],
 related_add=["smart-tv-iptv-players"],
),
"vlc-iptv": dict(
 app=dict(name="VLC media player", os="Windows, macOS, Linux, Android, iOS", free=True),
 kw=["iptv vlc", "vlc iptv", "vlc ip tv", "ip tv vlc", "iptv vlc media player", "iptv vlc player", "iptv sur vlc", "m3u player pc"],
 body_add="""
<h2>VLC as an IPTV checker</h2>
<p>Because VLC plays almost any stream format, it's the quickest way to check whether an M3U link works before blaming your TV app. Full steps in [[iptv-checker|IPTV checker]].</p>
""",
 faqs_add=[("Can VLC show a TV guide for IPTV?", "No. VLC plays channels but doesn't show an EPG. Use IPTV Smarters, TiviMate or Kodi for a full guide.")],
 related_add=["iptv-checker", "iptv-web-player"],
),
"kodi-iptv": dict(
 app=dict(name="Kodi", os="Windows, macOS, Linux, Android, iOS", free=True),
 kw=["kodi iptv", "kodi ip tv", "iptv sur kodi", "kodi iptv m3u", "kodi m3u", "m3u kodi", "kodi live tv", "vavoo kodi"],
 body_add="""
<h2>Avoid third-party Kodi \u201cbuilds\u201d</h2>
<p>Many Kodi builds and add-ons promoted online (including some that bundle IPTV lists) stream unlicensed content and can include malware. The PVR IPTV Simple Client from Kodi's official repository is all you need to use your own Mojo4K subscription.</p>
""",
 faqs_add=[("Do I need a Kodi build for IPTV?", "No. Use the official PVR IPTV Simple Client add-on with your M3U and EPG links.")],
),
"plex-iptv": dict(
 kw=["plex iptv", "plex iptv m3u", "plex m3u", "m3u plex", "jellyfin iptv", "emby iptv"],
 faqs_add=[("Can I watch Plex IPTV on Roku?", "Yes. Once your M3U is added to a Plex server through a tuner tool, the Roku Plex app can play the live channels.")],
 related_add=["iptv-roku", "iptv-web-player"],
),
"what-is-iptv": dict(
 kw=["what is iptv", "iptv what is it", "iptv for beginners", "ip television", "iptv tv", "television iptv", "tv ip", "ip tv", "ott tv", "ottiptv", "ott iptv", "iptv live", "live iptv", "iptv stream", "stream iptv", "iptv streaming service", "ip tv smart", "iptv live tv"],
 body_add="""
<h2>IPTV vs OTT: what's the difference?</h2>
<p>You'll see both terms. Strictly, IPTV is TV delivered over a managed IP network (like a telecom's TV service), while OTT (\u201cover the top\u201d) is video delivered over the open internet, like Netflix. In everyday use, \u201cIPTV\u201d now means live TV channels delivered over the internet to an app, which is technically OTT. Mojo4K is an OTT IPTV service: it works over any internet connection.</p>

<h2>IPTV for beginners: your first hour</h2>
<ol class="howto">
<li>Check your speed: 25 Mbps for 4K, 15 for Full HD.</li>
<li>Pick a device: a [[iptv-firestick|Fire TV Stick]] is the easiest start.</li>
<li>Install a player app such as [[tivimate|TiviMate]] or [[iptv-smarters-pro|IPTV Smarters]].</li>
<li>Get a [[iptv-free-trial|free trial]] login and enter it in the app.</li>
<li>Browse the TV guide, set favourites and try catch-up.</li>
</ol>
""",
 faqs_add=[("What is the difference between IPTV and OTT?", "Technically, IPTV uses a managed operator network and OTT uses the open internet. In everyday use, both describe watching TV channels over the internet.")],
 related_add=["pluto-tv-iptv", "iptv-vod"],
),
"is-iptv-legal-canada": dict(
 alt="fr/iptv-legal",
 kw=["iptv legal", "is iptv legal", "is iptv legal in canada", "iptv l\u00e9gal", "iptv legale", "iptv blocked canada"],
 body_add="""
<h2>Free and legal alternatives</h2>
<p>If you want guaranteed-licensed live TV at no cost, Pluto TV, Samsung TV Plus, LG Channels, Tubi and CBC Gem offer free ad-supported channels. See [[pluto-tv-iptv|Pluto TV and free legal IPTV]]. Prefer to read in French? [[fr/iptv-legal|L’IPTV est-il légal au Canada?]]</p>
""",
 related_add=["pluto-tv-iptv", "fr/iptv-legal"],
),
"iptv-m3u-playlist": dict(
 alt="fr/liste-m3u-iptv",
 kw=["m3u", "iptv m3u", "m3u iptv", "m3u ip tv", "ip tv m3u", "m3u list", "iptv m3u list", "iptv play list", "play list iptv", "iptv list", "ip tv list", "list iptv", "m3u8", "iptv m3u8", "m3u8 iptv", "m3u8 list", "m3u8 tv", "tv m3u", "iptv mu3", "mu3 iptv", "player m3u", "iptv player m3u", "m3u lista", "iptv listas m3u", "m3u premium", "m3u vod", "m3u downloader online"],
 body_add="""
<h2>M3U, M3U8 and \u201cMU3\u201d</h2>
<p>M3U8 is simply an M3U file saved in UTF-8, which displays accented channel names correctly; HLS streams also use the .m3u8 extension for their segment lists. \u201cMU3\u201d is a common typo for M3U. All three searches lead to the same thing: a playlist of stream addresses.</p>

<h2>Test your M3U link</h2>
<p>Paste it into VLC to confirm it works before troubleshooting your app. More checks, including account status and expiry, in [[iptv-checker|IPTV checker]]. Lire en français : [[fr/liste-m3u-iptv|liste M3U IPTV]].</p>
""",
 related_add=["iptv-checker", "fr/liste-m3u-iptv"],
),
"xtream-codes-iptv": dict(
 kw=["xtream codes", "xtream iptv", "xtream tv", "xtreamtv", "xtream iptv m3u", "iptv account", "iptv line", "iptv connect", "iptv login", "player_api"],
 body_add="""
<h2>Check your Xtream account status</h2>
<p>Most Xtream Codes servers return your account status, expiry date and allowed connections from the player_api.php address. We explain how to read it safely in [[iptv-checker|IPTV checker]]. For what's going on behind the server URL, see [[iptv-server|IPTV servers explained]].</p>
""",
 faqs_add=[("What is an IPTV line?", "Reseller shorthand for one subscriber account (a username and password) on an IPTV server.")],
 related_add=["iptv-checker", "iptv-server"],
),
"iptv-buffering-fix": dict(
 alt="fr/iptv-ne-fonctionne-plus",
 kw=["iptv buffering", "iptv not working", "iptv buffering fix", "iptv freezing", "iptv wifi", "starlink iptv", "iptv stable", "iptv sans coupure", "iptv ne fonctionne plus"],
 body_add="""
<h2>IPTV on Starlink and rural connections</h2>
<p>Starlink usually delivers enough speed for Full HD and often 4K, but brief dropouts during satellite handoffs can cause short freezes. Increase the buffer size in your app if it has the option (TiviMate and OTT Navigator do), prefer FHD channels for live sports and connect your streaming device by Ethernet to the Starlink router's adapter.</p>

<h2>Is it the server or your setup?</h2>
<p>If every channel freezes at the same moment in every app while your speed test is fine, the bottleneck is the provider's server. Our [[iptv-server|IPTV server guide]] explains why, and [[iptv-checker|IPTV checker]] shows how to confirm your login is active. En français : [[fr/iptv-ne-fonctionne-plus|IPTV qui ne fonctionne plus]].</p>
""",
 faqs_add=[("Does IPTV work on Starlink?", "Yes. Starlink typically supports Full HD and often 4K. Use Ethernet, increase the app buffer and choose FHD for live sports to avoid short freezes.")],
 related_add=["iptv-server", "iptv-checker", "fr/iptv-ne-fonctionne-plus"],
),
"iptv-reddit": dict(
 kw=["iptv reddit", "reddit iptv", "best iptv reddit", "reddit best iptv", "best iptv provider reddit", "best iptv service reddit", "iptv providers reddit", "iptv services reddit", "iptv subscription reddit", "iptv firestick reddit", "tivimate reddit", "iptvforum", "iptv forum", "kemo iptv reddit", "xtreme hd iptv reddit"],
 body_add="""
<h2>Forums and tutorial sites beyond Reddit</h2>
<p>Tutorial sites such as TROYPOINT publish Firestick and IPTV setup guides, and IPTV forums and Discord or Telegram groups often go deeper on technical setup than Reddit, but many are run by resellers, so treat recommendations there with the same caution. Our guide to [[iptv-reviews|reading IPTV reviews]] lists the warning signs, and [[iptv-alternatives|IPTV alternatives]] explains how to compare brands that come up in threads.</p>
""",
 faqs_add=[("Why won't Reddit IPTV subs name providers?", "Many communities ban provider names to avoid spam and legal issues. That's why detailed advice is often about apps and devices rather than services.")],
 related_add=["iptv-reviews", "iptv-alternatives"],
),
"iptv-faq": dict(
 kw=["iptv faq", "iptv questions", "iptv customer service", "iptv support"],
 faqs_add=[
  ("How much does IPTV cost?", "Mojo4K costs $9 for 1 month, $29 for 3 months, $39 for 6 months or $49 for a year on one device. See the IPTV price guide for a full comparison."),
  ("Which IPTV app should I use on my smart TV?", "IBO Player Pro on Samsung and LG (free for a year with the yearly plan), or a Fire TV Stick with TiviMate for the best experience."),
  ("Can I watch UFC, F1 and the Premier League?", "Yes. UFC, boxing PPV, every F1 session and major soccer leagues are included in every plan."),
  ("How do I check if my IPTV login is still active?", "Most apps show your expiry date in settings. You can also test your M3U link in VLC or ask support to check your account."),
  ("Is there a French version of your guides?", "Yes. See the French guides for Qu\u00e9bec, including meilleur IPTV, abonnement IPTV and lecteur IPTV."),
 ],
 related_add=["iptv-cost", "iptv-checker", "fr/meilleur-iptv"],
),
}
