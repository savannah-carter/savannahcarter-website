"""Rebuild savannahcarter.co.nz as a personal property CV site (no courses)."""
import os, sys, json, html

ROOT = sys.argv[1]
SITE = "https://www.savannahcarter.co.nz"
TICK = '<svg aria-hidden="true" viewBox="0 0 20 20" class="tick-icon" fill="currentColor"><path d="M7.6 14.2 3.8 10.4l1.4-1.4 2.4 2.4 6.2-6.2 1.4 1.4z"/></svg>'

def ticks(items, cls="stack-3 mt-6"):
    return '<ul class="ticks %s">%s</ul>' % (cls, "".join("<li>%s<span>%s</span></li>" % (TICK, i) for i in items))

SCHEMA = json.dumps({"@context": "https://schema.org", "@type": "Person", "name": "Savannah Carter",
                     "url": SITE + "/", "jobTitle": "Property investor",
                     "description": "Property investor buying, renovating, subdividing and selling houses across New Zealand.",
                     "image": SITE + "/assets/portrait-full.jpg", "address": {"@type": "PostalAddress", "addressCountry": "NZ"}})

NAV = [("deals.html", "Deals"), ("index.html#money-partners", "Money partners"), ("index.html#sell", "I buy property"), ("about.html", "About")]

def page(fname, title, desc, main, canon):
    nav = "".join('<a href="%s" class="nav-link nav-underline">%s</a>' % (h, t) for h, t in NAV)
    mnav = "".join('<li><a href="%s">%s</a></li>' % (h, t) for h, t in NAV)
    t = html.escape(title); d = html.escape(desc)
    out = f'''<!DOCTYPE html>
<html lang="en-NZ" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t}</title>
  <meta name="description" content="{d}">
  <meta name="author" content="Savannah Carter">
  <link rel="canonical" href="{SITE}/{canon}">
  <meta property="og:title" content="{t}">
  <meta property="og:description" content="{d}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{SITE}/{canon}">
  <meta property="og:site_name" content="Savannah Carter">
  <meta property="og:image" content="{SITE}/assets/portrait-full.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" type="image/png" href="assets/favicon-placeholder.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,700;12..96,800&family=Inter+Tight:ital,wght@0,400;0,500;0,600;0,700;1,400;1,700&display=swap">
  <link rel="stylesheet" href="styles.css">
  <noscript><style>.reveal{{opacity:1 !important;transform:none !important}}</style></noscript>
  <script type="application/ld+json">{SCHEMA}</script>
  <script src="script.js" defer></script>
  <script src="form.js" defer></script>
</head>
<body>
<a href="#main" class="skip-link">Skip to content</a>
<header class="site-header">
  <div class="container header-inner">
    <a href="index.html" class="wordmark-shimmer" aria-label="Savannah Carter, home"><span class="wordmark"><span class="wm-first">Savannah</span><span class="wm-last">Carter</span></span></a>
    <nav aria-label="Primary" class="primary-nav">
      {nav}
      <a href="contact.html" class="btn btn-primary nav-cta">Get in touch</a>
    </nav>
    <button type="button" class="menu-btn" data-menu-toggle aria-expanded="false" aria-controls="mobile-nav">Menu</button>
  </div>
  <nav id="mobile-nav" class="mobile-nav" aria-label="Mobile" hidden>
    <ul>{mnav}<li><a href="contact.html">Get in touch</a></li></ul>
  </nav>
</header>
<main id="main">
{main}
</main>
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <p class="wordmark on-dark"><span class="wm-first">Savannah</span><span class="wm-last">Carter</span></p>
        <p class="footer-text measure mt-4">Property investor buying, renovating, subdividing and selling houses across New Zealand.</p>
      </div>
      <nav aria-label="Site">
        <p class="eyebrow footer-col-title">Site</p>
        <ul class="footer-links mt-4">
          <li><a href="deals.html" class="nav-underline">Deals</a></li>
          <li><a href="about.html" class="nav-underline">About Savannah</a></li>
          <li><a href="contact.html" class="nav-underline">Contact</a></li>
        </ul>
      </nav>
      <nav aria-label="Work with me">
        <p class="eyebrow footer-col-title">Work with me</p>
        <ul class="footer-links mt-4">
          <li><a href="index.html#money-partners" class="nav-underline">Money partners</a></li>
          <li><a href="index.html#sell" class="nav-underline">I buy property</a></li>
        </ul>
      </nav>
    </div>
    <div class="footer-legal">
      <p class="disclaimer measure">Nothing on this site is an offer of financial products, an invitation to invest, or financial advice. Any arrangement with a money partner is private, agreed one to one and put in writing, and property carries risk, including the loss of money. Get your own legal and financial advice before you commit to anything.</p>
      <p class="copy">&copy; <span data-year>2026</span> Savannah Carter.</p>
    </div>
  </div>
</footer>
</body>
</html>
'''
    with open(os.path.join(ROOT, fname), "w", encoding="utf-8", newline="\n") as f:
        f.write(out)

# ---------- deal data (from the Property Dashboard, 14 Dec 26) ----------
# (street, town, strategy, bought, outcome, underway?)
DEALS = [
    ("South Road", "Hāwera", "Flip", "Oct 26", "Renovating", True),
    ("Miro Street", "Helensville", "Flip, joint venture", "Sep 26", "On the market", True),
    ("Anglem Street", "Invercargill", "Flip and subdivision", "Sep 26", "Renovating, subdivision consent granted", True),
    ("Fox Street", "Invercargill", "Flip", "Sep 26", "Renovating, listing soon", True),
    ("Hayton Road", "Christchurch", "Subdivision", "Jun 26", "Subdivision consent granted", True),
    ("Walsh Road", "New Plymouth", "Flip, joint venture", "Mar 26", "On the market", True),
    ("Johnston Street", "Gore", "Two units", "Jan 25", "On the market", True),
    ("Trevors Road", "Ashburton", "Rental and development", "Nov 23", "Rented, development planned", True),
    ("Balmoral Street", "Timaru", "Flip, joint venture", "May 26", "Sold at auction Aug 26", False),
    ("Bledisloe Street", "Auckland", "Flip, joint venture", "May 26", "Sold Oct 26", False),
    ("Cambridge Street", "Ashburton", "Flip, joint venture", "Apr 26", "Sold Oct 26", False),
    ("Pratley Crescent", "Ashburton", "Subdivision, joint venture", "Jul 25", "House and new section sold Mar 26", False),
    ("Oxford Street", "Ashburton", "Flip, joint venture", "Feb 25", "Sold Sep 25", False),
    ("Crawford Street", "Invercargill", "Flip", "Jan 25", "Sold Aug 25", False),
    ("Maitland Street", "Invercargill", "Flip, joint venture", "Oct 24", "Sold May 25", False),
    ("Morton Street", "Invercargill", "Flip, joint venture", "Oct 24", "Sold Mar 25", False),
    ("Opoho Road", "Dunedin", "Back-to-back resale", "Sep 24", "Sold Sep 24", False),
    ("St Andrew Street", "Invercargill", "Flip", "Aug 24", "Sold Dec 24", False),
    ("St Andrew Street", "Invercargill", "Subdivision", "Jun 24", "Section sold Jul 25, house sold Sep 25", False),
    ("Metzger Street", "Invercargill", "Flip", "May 24", "Sold Sep 24", False),
    ("William Street", "Invercargill", "Resold unrenovated", "Feb 24", "Sold Mar 24", False),
    ("Ritchie Street", "Invercargill", "Flip, joint venture", "Nov 23", "Sold Jul 24", False),
    ("Mavora Crescent", "Invercargill", "First flip", "Jul 23", "Sold Nov 23", False),
]
assert len(DEALS) == 23
UNDERWAY = [d for d in DEALS if d[5]]
SOLD = [d for d in DEALS if not d[5]]

# live listings for deals on the market (from agents' emails, 14 Dec 26)
LISTINGS = {
    "Walsh Road": "https://www.trademe.co.nz/a/property/residential/sale/taranaki/new-plymouth/westown/listing/6274905245",
    "Johnston Street": "https://www.propertybrokers.co.nz/residential/sale/16a-b-johnston-street-gore-gore",
}

def table(ds, caption):
    # card grid (she did not like tables, 14 Dec 26)
    cards = "".join(
        '<li class="reveal"><div class="premium-card card-lift card h-full"><p class="eyebrow c-quiet">%s</p>'
        '<h3 class="h-xl mt-3">%s</h3><p class="small mt-1">%s · bought %s</p><p class="deal-status mt-4">%s</p>%s</div></li>'
        % (st, s, t, b, o, ('<p class="mt-3"><a href="%s" target="_blank" rel="noopener" class="nav-underline link-strong">View the listing</a></p>' % LISTINGS[s]) if s in LISTINGS else "")
        for s, t, st, b, o, _ in ds)
    return '<ul class="deal-grid grid gap-6 sm-cols-2 lg-cols-3 mt-10" aria-label="%s">%s</ul>' % (caption, cards)

STATS = ('<section class="section tone-alt"><div class="container"><div class="grid gap-8 sm-cols-3">'
         '<div class="reveal"><p class="stat">23 deals</p><p class="measure mt-2 small">bought since July 2023</p></div>'
         '<div class="reveal" style="transition-delay:0.1s"><p class="stat">%d sold</p><p class="measure mt-2 small">and %d underway right now</p></div>'
         '<div class="reveal" style="transition-delay:0.2s"><p class="stat">10 towns</p><p class="measure mt-2 small">from Invercargill to Auckland</p></div>'
         '</div></div></section>') % (len(SOLD), len(UNDERWAY))

# ---------- home ----------
recent = DEALS[:6]
cards = "".join(
    '<div class="reveal"><div class="premium-card card-lift card h-full"><p class="eyebrow c-quiet">%s</p>'
    '<h3 class="h-xl mt-3">%s</h3><p class="small mt-1">%s</p><p class="deal-status mt-4">%s</p>%s</div></div>' % (st, s, t, o,
    ('<p class="mt-3"><a href="%s" target="_blank" rel="noopener" class="nav-underline link-strong">View the listing</a></p>' % LISTINGS[s]) if s in LISTINGS else "")
    for s, t, st, b, o, _ in recent)

home = f'''<section class="hero"><div class="container grid gap-10 items-center lg-hero">
<div>
<div class="reveal"><p class="eyebrow c-amber">Property investor, New Zealand</p></div>
<div class="reveal" style="transition-delay:0.1s"><h1 class="h1 h1-home mt-4">I buy, renovate and sell <span class="accent-italic">houses</span> across New Zealand.</h1></div>
<div class="reveal" style="transition-delay:0.2s"><p class="measure mt-6 lead">Twenty-three deals since 2023, from Invercargill to Auckland. I practised law and traded property on the side until the side became the work. I left law after my fifth flip, and now I do this full time, alongside a small group of money partners.</p></div>
<div class="reveal" style="transition-delay:0.3s"><div class="btn-row mt-8"><a href="deals.html" class="btn btn-primary">See my deals</a><a href="contact.html" class="btn btn-secondary">Get in touch</a></div></div>
</div>
<div class="reveal" style="transition-delay:0.2s"><img src="assets/portrait-full.jpg" alt="Savannah Carter" width="720" height="1280" class="img-rounded img-hero"></div>
</div></section>
{STATS}
<section class="section"><div class="container"><div class="grid gap-10 lg-split-a lg-gap-16">
<div class="reveal"><img src="assets/site-demo.jpg" alt="Taking a plaster wall down during one of my renovations" width="1200" height="912" loading="lazy" class="img-rounded"></div>
<div class="reveal" style="transition-delay:0.1s"><p class="eyebrow c-amber">What I do</p><h2 class="h2 mt-4">Houses that need <span class="accent-italic">work</span>, and sites with room to grow</h2><p class="measure mt-5 body">Most of my deals are tired houses I renovate and sell. Some have land I can subdivide, and a few I resell without touching. I work with builders, agents and lawyers I trust in each town, and I know my numbers before I buy.</p>
{ticks(["Renovations and resales", "Subdivisions, selling the house and the new section", "Joint ventures with other investors and builders", "Rental and development projects"])}</div>
</div></div></section>
<section class="section tone-alt"><div class="container"><div class="reveal"><p class="eyebrow c-amber">Recent deals</p><h2 class="h2 mt-4">What I am <span class="accent-italic">working</span> on</h2></div>
<div class="grid gap-6 lg-cols-3 mt-10">{cards}</div>
<div class="reveal mt-10"><a href="deals.html" class="nav-underline link-strong">See all 23 deals</a></div></div></section>
<section id="money-partners" class="section"><div class="container"><div class="grid gap-10 lg-split-a lg-gap-16">
<div class="reveal"><p class="eyebrow c-amber">Money partners</p><h2 class="h2 mt-4">I work with private <span class="accent-italic">money</span> partners</h2><p class="measure mt-5 body">Alongside bank and non-bank lending, my deals are funded by a small group of private money partners. Some lend against a specific property. Others come into a deal as a joint venture partner. Every arrangement is agreed one to one, put in writing, and tied to a real property you can look up.</p><p class="measure mt-4 body">If you have money you would like working in property and want to hear how I do it, I am always happy to have a conversation.</p>
<div class="btn-row mt-8"><a href="contact.html?about=partner" class="btn btn-primary">Talk to me about being a money partner</a></div>
<p class="measure mt-6 note">This is not an offer to invest. Any arrangement is private and made one to one. Get your own legal and financial advice before you commit.</p></div>
<div class="reveal" style="transition-delay:0.1s"><div class="premium-card card"><h3 class="h-xl">What working with me looks like</h3>
{ticks(["A specific property, not a pooled fund", "The arrangement agreed in writing before any money moves", "Regular updates on the build, the budget and the sale", "Straight answers when something changes"], "stack-3 mt-5")}</div></div>
</div></div></section>
<section id="sell" class="section tone-alt"><div class="container"><div class="grid gap-10 lg-split-a lg-gap-16">
<div class="reveal"><p class="eyebrow c-amber">Selling a property</p><h2 class="h2 mt-4">Thinking of <span class="accent-italic">selling</span>?</h2><p class="measure mt-5 body">I buy houses that need work, sections with room to subdivide, and properties where the owner wants a simple, certain sale. Condition is not a problem, and I buy across New Zealand.</p>
<div class="btn-row mt-8"><a href="contact.html?about=sell" class="btn btn-primary">Tell me about your property</a></div></div>
<div class="reveal" style="transition-delay:0.1s"><div class="premium-card card"><h3 class="h-xl">What I look for</h3>
{ticks(["Tired houses that need a renovation", "Bigger sections that could be subdivided", "Deceased estates, mortgagee and other sales that need to happen", "Owners who want a private sale without open homes"], "stack-3 mt-5")}</div></div>
</div></div></section>
'''
page("index.html", "Savannah Carter · Property investor, New Zealand",
     "Savannah Carter buys, renovates, subdivides and sells houses across New Zealand. 23 deals since 2023. Get in touch about being a money partner or selling a property.",
     home, "")

# ---------- before and after photos (from her OneDrive deal folders; mix of rooms) ----------
BA = [("bledisloe", "Bledisloe Street", "Auckland", "Back of the house"), ("cambridge", "Cambridge Street", "Ashburton", "Lounge"),
      ("morton", "Morton Street", "Invercargill", "Kitchen"), ("st-andrew", "St Andrew Street", "Invercargill", "Lounge"),
      ("metzger", "Metzger Street", "Invercargill", "Bathroom"), ("ritchie", "Ritchie Street", "Invercargill", "Bathroom"),
      ("mavora", "Mavora Crescent", "Invercargill", "Kitchen")]
ba_cards = "".join(
    '<div class="reveal ba-card"><div class="ba-pair">'
    '<figure><img src="assets/deals/%s-before.jpg" alt="%s, %s before the renovation" width="1000" height="750" loading="lazy"><figcaption>Before</figcaption></figure>'
    '<figure><img src="assets/deals/%s-after.jpg" alt="%s, %s after the renovation" width="1000" height="750" loading="lazy"><figcaption>After</figcaption></figure>'
    '</div><p class="mt-3"><span class="deal-street">%s</span> <span class="deal-town">%s</span> <span class="deal-town">· %s</span></p></div>'
    % (k, s, r.lower(), k, s, r.lower(), s, t, r)
    for k, s, t, r in BA)
BA_SECTION = ('<section class="section"><div class="container"><div class="reveal"><h2 class="h2">Before and <span class="accent-italic">after</span></h2>'
              '<p class="measure mt-4 body">A look inside and outside some of my finished renovations.</p></div>'
              '<div class="grid gap-10 lg-cols-2 mt-10">%s</div></div></section>') % ba_cards

# ---------- deals ----------
deals = f'''<section class="section"><div class="container"><div class="reveal max-3xl"><p class="eyebrow c-amber">Deals</p><h1 class="h1 mt-4">Twenty-three deals since <span class="accent-italic">2023</span></h1><p class="measure mt-6 lead">Every property I have bought, newest first. Flips, subdivisions, joint ventures and a rental and development project, across ten towns from Invercargill to Auckland.</p></div></div></section>
{STATS}
<section class="section"><div class="container"><div class="reveal"><h2 class="h2">Underway <span class="accent-italic">now</span></h2><p class="measure mt-4 body">{len(UNDERWAY)} properties being renovated, subdivided, sold or held.</p></div>
{table(UNDERWAY, "Deals underway")}</div></section>
<section class="section tone-alt"><div class="container"><div class="reveal"><h2 class="h2">Completed</h2><p class="measure mt-4 body">{len(SOLD)} properties bought and sold.</p></div>
{table(SOLD, "Completed deals")}</div></section>
{BA_SECTION}
<section class="section"><div class="container"><div class="reveal max-3xl"><h2 class="h2">Want to be part of the <span class="accent-italic">next</span> one?</h2><p class="measure mt-5 body">I work with private money partners, and I am always looking for the next property. If either is you, get in touch.</p><div class="btn-row mt-8"><a href="contact.html?about=partner" class="btn btn-primary">Become a money partner</a><a href="contact.html?about=sell" class="btn btn-secondary">I buy property</a></div></div></div></section>
'''
page("deals.html", "Deals · Savannah Carter",
     "All 23 property deals Savannah Carter has bought since 2023: flips, subdivisions and joint ventures across New Zealand.",
     deals, "deals")

# ---------- about ----------
TIMELINE = [
    ("2023", "My first flip, on Mavora Crescent in Invercargill, while I was still practising law. Then a rental and development project in Ashburton and my first joint venture."),
    ("2024", "Seven purchases. My first subdivision, my first back-to-back resale, and enough deals that I left law after my fifth flip."),
    ("2025", "Four purchases, including a two-lot subdivision in Ashburton with a joint venture partner."),
    ("2026", "Nine purchases and new markets: Timaru, Christchurch, New Plymouth, Hāwera and Auckland."),
]
tl = "".join('<li class="timeline-item reveal"><p class="stat c-amber">%s</p><p class="measure mt-2 body">%s</p></li>' % y for y in TIMELINE)
about = f'''<section class="section"><div class="container"><div class="grid gap-10 lg-split-a lg-gap-16 items-center">
<div class="reveal"><p class="eyebrow c-amber">About</p><h1 class="h1 mt-4">From law to <span class="accent-italic">property</span></h1><p class="measure mt-6 lead">I practised law and traded property on the side until the side became the work. I left law after my fifth flip. Since then I have bought twenty-three properties across New Zealand, renovating, subdividing and selling, mostly in partnership with people who back me.</p><p class="measure mt-4 body">Most of what I know came from the deals that were harder than they needed to be. I price work from quotes now, not from memory, I count the weeks a project costs, and I know my walk away number before I make an offer.</p></div>
<div class="reveal" style="transition-delay:0.1s"><img src="assets/portrait-full.jpg" alt="Savannah Carter" width="720" height="1280" class="img-rounded img-about"></div>
</div></div></section>
<section class="section tone-alt"><div class="container"><div class="reveal"><p class="eyebrow c-amber">My property journey</p><h2 class="h2 mt-4">Year by <span class="accent-italic">year</span></h2></div><ol class="timeline mt-10">{tl}</ol></div></section>
<section class="section"><div class="container"><div class="grid gap-10 lg-split-a lg-gap-16">
<div class="reveal"><p class="eyebrow c-amber">How I work</p><h2 class="h2 mt-4">Numbers first, <span class="accent-italic">always</span></h2>
{ticks(["The budget comes from quotes before I buy", "Holding costs counted by the week", "Builders, agents and lawyers I trust in each town", "Partners get the real numbers, good or bad"])}</div>
<div class="reveal" style="transition-delay:0.1s"><div class="premium-card card"><h3 class="h-xl">Work with me</h3><p class="measure mt-4 small">I work with private money partners, and I am always looking for the next property to buy.</p><div class="btn-row mt-6"><a href="contact.html?about=partner" class="btn btn-primary">Money partners</a><a href="contact.html?about=sell" class="btn btn-secondary">I buy property</a></div></div></div>
</div></div></section>
'''
page("about.html", "About · Savannah Carter",
     "Savannah Carter left law after her fifth flip. Since 2023 she has bought 23 properties across New Zealand.",
     about, "about")

# ---------- contact ----------
contact = f'''<section class="section"><div class="container"><div class="grid gap-10 lg-split-a lg-gap-16">
<div class="reveal"><p class="eyebrow c-amber">Contact</p><h1 class="h1 mt-4">Let's <span class="accent-italic">talk</span></h1><p class="measure mt-6 lead">Whether you are interested in being a money partner or you have a property to sell, this form comes straight to me and I will get back to you within two working days.</p>
<div class="premium-card card mt-8"><h2 class="h-xl">Money partners</h2><p class="measure mt-3 small">Tell me a little about yourself and how you would like to be involved. I will set up a call to talk it through. Nothing is agreed until it is in writing.</p></div>
<div class="premium-card card mt-6"><h2 class="h-xl">Selling a property</h2><p class="measure mt-3 small">Tell me the address, its condition and your timing. I will let you know quickly whether it suits me.</p></div></div>
<div class="reveal" style="transition-delay:0.1s"><div class="premium-card card-lift card"><h2 class="h-2xl">Send me a message</h2><div class="mt-6">
<form class="lead-form" data-lead-form data-form="Enquiry" data-success="Thanks, I have got it. I will come back to you within two working days." data-extra-fields="about,involvement,address,town,condition,timeframe" novalidate>
<div><label class="label" for="c-about">I'm getting in touch about</label><select class="input" id="c-about" name="about" required data-about><option value="" disabled selected>Choose one</option><option value="Becoming a money partner">Becoming a money partner</option><option value="Selling a property">Selling a property</option><option value="Something else">Something else</option></select></div>
<div class="form-row"><div><label class="label" for="c-name">Name</label><input class="input" id="c-name" name="name" autocomplete="name" maxlength="120" placeholder="Your name"></div>
<div><label class="label" for="c-email">Email</label><input class="input" id="c-email" name="email" type="email" required autocomplete="email" maxlength="255" placeholder="you@example.co.nz"></div></div>
<div><label class="label" for="c-phone">Phone</label><input class="input" id="c-phone" name="phone" type="tel" autocomplete="tel" maxlength="40" placeholder="021 234 5678"></div>
<div data-show-for="Becoming a money partner" hidden><label class="label" for="c-involvement">How would you like to be involved</label><select class="input" id="c-involvement" name="involvement"><option value="" selected>Choose one</option><option value="Lending against a property">Lending against a property</option><option value="Joint venture on a deal">Joint venture on a deal</option><option value="Not sure yet">Not sure yet, keen to talk</option></select></div>
<div data-show-for="Selling a property" hidden class="stack-fields"><div><label class="label" for="c-address">Property address</label><input class="input" id="c-address" name="address" maxlength="200" placeholder="Street address"></div>
<div class="form-row"><div><label class="label" for="c-town">Town</label><input class="input" id="c-town" name="town" maxlength="80" placeholder="Town or city"></div>
<div><label class="label" for="c-timeframe">When do you want to sell</label><select class="input" id="c-timeframe" name="timeframe"><option value="" selected>Choose one</option><option value="As soon as possible">As soon as possible</option><option value="Within three months">Within three months</option><option value="Later, just exploring">Later, just exploring</option></select></div></div>
<div><label class="label" for="c-condition">Condition</label><select class="input" id="c-condition" name="condition"><option value="" selected>Choose one</option><option value="Needs a lot of work">Needs a lot of work</option><option value="Needs some updating">Needs some updating</option><option value="Good condition">Good condition</option><option value="Bare land or section">Bare land or section</option></select></div></div>
<div><label class="label" for="c-message">Message</label><textarea class="input" id="c-message" name="message" rows="5" maxlength="2000" placeholder="Anything you would like me to know"></textarea></div>
<div aria-hidden="true" class="hp"><label for="c-company">Company</label><input id="c-company" name="company" tabindex="-1" autocomplete="off"></div>
<p role="alert" class="form-error" data-form-error hidden></p>
<button type="submit" class="btn form-submit btn-primary">Send it through</button>
<p class="consent">Your details come straight to me by email and are only used to reply to you.</p></form></div></div></div>
</div></div></section>
<script>
(function () {{
  var sel = document.querySelector("[data-about]");
  if (!sel) return;
  var form = sel.form;
  function sync() {{
    document.querySelectorAll("[data-show-for]").forEach(function (el) {{
      el.hidden = el.getAttribute("data-show-for") !== sel.value;
    }});
    var v = sel.value;
    form.setAttribute("data-form", v === "Becoming a money partner" ? "Money partner enquiry" : v === "Selling a property" ? "Property for sale" : "Enquiry");
  }}
  var q = new URLSearchParams(location.search).get("about");
  if (q === "partner") sel.value = "Becoming a money partner";
  if (q === "sell") sel.value = "Selling a property";
  sel.addEventListener("change", sync);
  sync();
}})();
</script>
'''
page("contact.html", "Contact · Savannah Carter",
     "Get in touch with Savannah Carter about being a money partner or selling a property.",
     contact, "contact")

# ---------- 404 ----------
nf = '<div class="notfound"><div class="notfound-inner"><h1>404</h1><h2 class="mt-4">That page is <span class="accent-italic">not</span> here</h2><p class="mt-2 small">The page has moved or never existed. Start again from the home page.</p><div class="mt-6"><a href="index.html" class="btn btn-primary">Go home</a></div></div></div>'
page("404.html", "Page not found · Savannah Carter", "Page not found.", nf, "404")

# ---------- redirect stubs for old course URLs ----------
OLD = ["resources.html", "courses/index.html", "courses/trading-course.html", "courses/trading-room.html",
       "courses/first-flip.html", "blog/index.html", "blog/how-to-appraise-a-trade.html",
       "blog/what-i-got-wrong-on-my-first-flip.html", "blog/when-you-are-not-ready-yet.html"]
for p in OLD:
    up = "../" if "/" in p else ""
    with open(os.path.join(ROOT, p), "w", encoding="utf-8", newline="\n") as f:
        f.write('<!DOCTYPE html><html lang="en-NZ"><head><meta charset="utf-8"><meta name="robots" content="noindex">'
                '<title>Savannah Carter</title><link rel="canonical" href="%s/"><meta http-equiv="refresh" content="0; url=%sindex.html">'
                '</head><body><p><a href="%sindex.html">Go to the home page</a></p></body></html>\n' % (SITE, up, up))

# ---------- sitemap ----------
urls = ["", "deals", "about", "contact"]
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u in urls:
        f.write("  <url><loc>%s/%s</loc><lastmod>2026-12-14</lastmod></url>\n" % (SITE, u))
    f.write("</urlset>\n")
print("built", len(DEALS), "deals;", len(SOLD), "sold,", len(UNDERWAY), "underway")
