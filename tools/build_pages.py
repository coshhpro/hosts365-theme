"""Builds the Hosts365 page patterns. Run from anywhere; writes into the theme's patterns folder."""
import json

THEME = "/home/claude/hosts365-theme/patterns"
UP = "/wp-content/uploads/2026/12/"
TH = lambda f: "<?php echo esc_url( get_theme_file_uri( 'assets/img/" + f + "' ) ); ?>"
IMG = {
    "fh-real": (TH("fleet-halo-dashboard.webp"), "Fleet Halo dashboard: fleet availability, VOR, safety inspections, defects and brake tests"),
    "site-fh": (TH("site-fleet-halo.webp"), "The fleet-halo.co.uk website, designed and built by Hosts365"),
    "site-ps": (TH("site-plant-safe.webp"), "The plant-safe.co.uk website, designed and built by Hosts365"),
    "site-li": (TH("site-linter-interiors.webp"), "The Linter Interiors website, designed and built by Hosts365"),
    "site-gbs": (TH("site-gbs247.webp"), "The GBS247 online shop, a bespoke ecommerce site built by Hosts365"),
    "fh-dash": (UP + "Fleet-Halo-dashboard.webp", "Fleet Halo dashboard showing fleet availability, VOR, PMIs due and open defects"),
    "fh-plan": (UP + "Fleet-Halo-PMI-planner.webp", "Fleet Halo PMI planner by ISO week"),
    "fh-pmi": (UP + "Fleet-Halo-PMI-on-tablet.webp", "Fleet Halo PMI inspection sheet on a tablet"),
    "fh-drv": (UP + "Fleet-Halo-driver-check.webp", "Fleet Halo driver walkaround check on a phone"),
    "ps-cal": (UP + "PlantSafe-service-calendar.jpg", "PlantSafe service calendar showing services due, overdue and completed"),
    "ps-job": (UP + "PlantSafe-job-sheet-on-tablet.jpg", "PlantSafe job sheet on a tablet"),
    "ps-rec": (UP + "PlantSafe-signed-record.jpg", "A signed and archived service record in PlantSafe"),
    "ps-trend": (UP + "PlantSafe-failure-trends.jpg", "PlantSafe failure trends page with a monthly chart"),
    "site-r365": (TH("site-roam365.webp"), "The roam365.co.uk travel eSIM store, designed, built and run by Hosts365"),
    "r365-dest": (TH("roam365-destination.webp"), "A Roam365 destination page with data plans and Unlimited plans for Spain"),
    "r365-aff": (TH("roam365-affiliates.webp"), "The Roam365 affiliate programme page with tiered commission"),
    "r365-app": (TH("roam365-app.webp"), "The Roam365 iPhone app: destination search, Unlimited plans and topping up an eSIM"),
}
J = lambda o: json.dumps(o, separators=(",", ":"))


def sec(inner, bg=None, top=True):
    a = {"align": "full", "style": {"spacing": {"padding": {"top": "var:preset|spacing|60" if top else "0", "bottom": "var:preset|spacing|60"}}}, "layout": {"type": "constrained"}}
    c = "wp-block-group alignfull"
    if bg:
        a["backgroundColor"] = bg
        c += f" has-{bg}-background-color has-background"
    pt = "var(--wp--preset--spacing--60)" if top else "0"
    return f'<!-- wp:group {J(a)} --><div class="{c}" style="padding-top:{pt};padding-bottom:var(--wp--preset--spacing--60)">{inner}</div><!-- /wp:group -->'


def wide(i):
    return f'<!-- wp:group {{"align":"wide","layout":{{"type":"constrained","justifyContent":"left","contentSize":"760px"}}}} --><div class="wp-block-group alignwide">{i}</div><!-- /wp:group -->'


def grid(*cards, minw="16rem"):
    a = {"align": "wide", "style": {"spacing": {"blockGap": "1.5rem"}}, "layout": {"type": "grid", "minimumColumnWidth": minw}}
    return f'<!-- wp:group {J(a)} --><div class="wp-block-group alignwide">' + "".join(cards) + "</div><!-- /wp:group -->"


def split(left, right, flip=False):
    """Two columns, text + image, stacking on mobile."""
    cols = [left, right] if not flip else [right, left]
    out = '<!-- wp:columns {"align":"wide","verticalAlignment":"center","style":{"spacing":{"blockGap":{"left":"4rem"}}}} --><div class="wp-block-columns alignwide are-vertically-aligned-center">'
    for c in cols:
        out += f'<!-- wp:column {{"verticalAlignment":"center"}} --><div class="wp-block-column is-vertically-aligned-center">{c}</div><!-- /wp:column -->'
    return out + "</div><!-- /wp:columns -->"


def img(key, cls="h365-shot"):
    src, alt = IMG[key]
    if cls != "h365-shot":
        return f'<!-- wp:image {{"sizeSlug":"full","linkDestination":"none","className":"{cls}"}} --><figure class="wp-block-image size-full {cls}"><img src="{src}" alt="{alt}" loading="lazy"/></figure><!-- /wp:image -->'
    return f'<!-- wp:image {{"sizeSlug":"full","linkDestination":"none","className":"h365-shot"}} --><figure class="wp-block-image size-full h365-shot"><img src="{src}" alt="{alt}" loading="lazy"/></figure><!-- /wp:image -->'


eb = lambda t: f'<!-- wp:paragraph {{"className":"is-style-eyebrow"}} --><p class="is-style-eyebrow">{t}</p><!-- /wp:paragraph -->'


def h(l, t, white=False):
    if white:
        return f'<!-- wp:heading {{"level":{l},"textColor":"white"}} --><h{l} class="wp-block-heading has-white-color has-text-color">{t}</h{l}><!-- /wp:heading -->'
    return f'<!-- wp:heading {{"level":{l}}} --><h{l} class="wp-block-heading">{t}</h{l}><!-- /wp:heading -->'


def p(t, c="slate", s="large"):
    return f'<!-- wp:paragraph {{"textColor":"{c}","fontSize":"{s}"}} --><p class="has-{c}-color has-text-color has-{s}-font-size">{t}</p><!-- /wp:paragraph -->'


def btn(t, u, light=False):
    if light:
        return f'<!-- wp:buttons --><div class="wp-block-buttons"><!-- wp:button {{"backgroundColor":"white","textColor":"midnight"}} --><div class="wp-block-button"><a class="wp-block-button__link has-midnight-color has-white-background-color has-text-color has-background wp-element-button" href="{u}">{t}</a></div><!-- /wp:button --></div><!-- /wp:buttons -->'
    return f'<!-- wp:buttons --><div class="wp-block-buttons"><!-- wp:button --><div class="wp-block-button"><a class="wp-block-button__link wp-element-button" href="{u}">{t}</a></div><!-- /wp:button --></div><!-- /wp:buttons -->'


def ul(items, col="#334155"):
    return f'<!-- wp:list {{"style":{{"color":{{"text":"{col}"}}}}}} --><ul style="color:{col}" class="wp-block-list has-text-color">' + "".join(f"<!-- wp:list-item --><li>{i}</li><!-- /wp:list-item -->" for i in items) + "</ul><!-- /wp:list -->"


def card(i):
    return f'<!-- wp:group {{"className":"h365-card","style":{{"spacing":{{"padding":{{"top":"2rem","bottom":"2rem","left":"2rem","right":"2rem"}}}}}},"layout":{{"type":"flex","orientation":"vertical"}}}} --><div class="wp-block-group h365-card" style="padding-top:2rem;padding-right:2rem;padding-bottom:2rem;padding-left:2rem">{i}</div><!-- /wp:group -->'


def wordmark(name, bold, dark):
    col = ',"textColor":"white"' if dark else ""
    cls = "has-white-color has-text-color " if dark else ""
    return f'<!-- wp:paragraph {{"fontSize":"xx-large","fontFamily":"space-grotesk"{col}}} --><p class="{cls}has-space-grotesk-font-family has-xx-large-font-size">{name}<strong>{bold}</strong></p><!-- /wp:paragraph -->'


cta = lambda head, sub: sec(wide(h(2, head, True) + p(sub, "line") + btn("Start a project →", "/contact/", True)), "midnight")
hero = lambda e, t, s, b=None: sec(wide(eb(e) + h(1, t) + p(s) + (btn(*b) if b else "")))
small = lambda t: p(t, s="medium")


def testimonial(text, who, role):
    return (f'<!-- wp:group {{"align":"wide","className":"h365-testimonial","layout":{{"type":"constrained","contentSize":"820px"}}}} --><div class="wp-block-group alignwide h365-testimonial">'
            + eb("What clients say")
            + f'<!-- wp:quote {{"className":"h365-quote"}} --><blockquote class="wp-block-quote h365-quote"><!-- wp:paragraph --><p>{text}</p><!-- /wp:paragraph --><cite><strong>{who}</strong><br>{role}</cite></blockquote><!-- /wp:quote -->'
            + '</div><!-- /wp:group -->')


LYNSEY = testimonial("Love my new website, easy to upload and change my photographs and the site is a lot faster than my old website. Hosts365 were great to work with, understood the project and nothing was too much trouble, and I am picky, as they would agree :) Thanks so much, I love it.",
                     "Lynsey", "Linter Interiors, Wynyard")


NDW_URL = "https://nextdaywebsite.co.uk"
NDW_MARK = "/wp-content/themes/hosts365/assets/brand/ndw-mark.svg"


def ndw_band(eyebrow="On a budget?", heading="Just need a simple website, fast?"):
    """Sister-brand promo for Next Day Website. Deliberately shows no price on Hosts365."""
    html = (
        '<div class="ndw-band">'
        '<div class="ndw-copy">'
        f'<p class="ndw-brand"><img src="{NDW_MARK}" alt="" width="40" height="40"> Next Day <strong>Website</strong></p>'
        f'<p class="ndw-eyebrow">{eyebrow}</p>'
        f'<h2 class="ndw-h">{heading}</h2>'
        '<p class="ndw-lead">Our sister service, Next Day Website, gets local businesses online on a budget. '
        'You send your details, we build the site, and it\'s live within 24 hours.</p>'
        '<ul class="ndw-ticks"><li>Up to five pages, built for you</li><li>Your own .co.uk domain, hosting and business email</li>'
        '<li>Works on phones, with tap-to-call and directions</li><li>Free preview before you order, and no contract</li></ul>'
        f'<p class="ndw-actions"><a class="ndw-btn" href="{NDW_URL}" target="_blank" rel="noopener">Visit nextdaywebsite.co.uk ↗</a>'
        '<span class="ndw-note">Need something bespoke instead? <a href="/contact/">Talk to Hosts365</a>.</span></p>'
        '</div>'
        '<div class="ndw-visual" aria-hidden="true"><div class="ndw-frame"><div class="ndw-bar"><i></i><i></i><i></i></div>'
        '<div class="ndw-page"><div class="ndw-hero"><span class="ndw-pill">Plumbing &amp; heating · Durham</span>'
        '<b>Your business online by tomorrow.</b><span class="ndw-cta">Call now</span></div>'
        '<div class="ndw-rows"><span></span><span></span><span></span></div></div></div>'
        '<div class="ndw-live"><i></i><span><b>yourbusiness.co.uk</b>Live and taking enquiries</span></div></div>'
        '</div>'
    )
    return f'<!-- wp:html -->{html}<!-- /wp:html -->'


def ndw_card():
    return card(f'<!-- wp:html --><p class="ndw-brand ndw-brand--sm"><img src="{NDW_MARK}" alt="" width="32" height="32"> Next Day <strong>Website</strong></p><!-- /wp:html -->'
                + h(3, "Sole trader or small local business?")
                + small("If you just need a simple, professional site quickly and on a budget, our sister service Next Day Website gets you live within 24 hours.")
                + f'<!-- wp:paragraph --><p><a href="{NDW_URL}" target="_blank" rel="noopener"><strong>Visit nextdaywebsite.co.uk ↗</strong></a></p><!-- /wp:paragraph -->')

pages = {}

pages["business"] = (
    hero("For business", "Software and websites built around how your business actually works.",
         "Spreadsheets, paper forms and software that almost fits cost you hours every week. We build web systems your team will use, on the shop floor, in the cab or at a desk.",
         ("Book a free consultation →", "/contact/"))
    + sec(wide(h(2, "What we build")) + grid(
        card(h(3, "Bespoke web apps") + small("Booking, job tracking, quoting, stock or anything else your team does by hand today.")),
        card(h(3, "Compliance &amp; records") + small("Digital checks, inspections and signed records that stand up to an audit.")),
        card(h(3, "Websites &amp; shops") + small("Fast, professional company websites that bring in enquiries and sales.")),
        card(h(3, "Integrations") + small("Connect the tools you already use so data is entered once, not three times."))), "mist")
    + sec(split(eb("Proof, not promises") + h(2, "We build and run our own business software")
                + p('Fleet Halo keeps HGV fleets DVSA-ready. Plant Safe gives engineering sites audit-ready inspection records. Both are live subscription platforms, so we know what it takes to build software people rely on every day.')
                + btn("See our products →", "/products/"), img("fh-real")))
    + sec(grid(
        card(h(3, "You work with the developer") + small("No account managers. The person you talk to builds it.")),
        card(h(3, "Real industry experience") + small("Built by someone who works in health, safety and compliance, not just code.")),
        card(h(3, "Looked after long-term") + small("UK hosting, updates, backups and changes handled once you're live."))), "mist")
    + sec(grid(ndw_card(), minw="20rem"))
    + cta("Got a process that should be easier?", "Tell us how it works today. We'll tell you honestly whether software will help.")
)

pages["home-personal"] = (
    hero("For home &amp; personal", "A website that's properly yours, without the jargon.",
         "Whether you're a sole trader, run a club or just want a proper home online, we'll design it, build it and look after it, explained in plain English.",
         ("Tell us what you need →", "/contact/"))
    + sec(wide(h(2, "Who we help")) + grid(
        card(h(3, "Sole traders") + small("Tradespeople, therapists, makers: a site that brings in work and looks the part.")),
        card(h(3, "Clubs &amp; charities") + small("Fixtures, events, news and memberships in one easy place to update.")),
        card(h(3, "Portfolios") + small("Show off your work, your photography or your story.")),
        card(h(3, "Existing sites") + small("Slow, broken or dated? We'll fix it up or start fresh."))), "mist")
    + sec(wide(h(2, "Everything taken care of") + p("You get a finished website, not a box of parts. Every site comes with the essentials, and we stay on hand once it's live.")
               + ul(["Designed for you, not from a template", "Looks great on phones, tablets and computers", "Contact forms and enquiry emails set up",
                     "Found on Google with the basics done right", "Secure UK hosting, updates and backups", "Changes made for you when you need them"])))
    + sec(ndw_band(), "mist")
    + sec(LYNSEY)
    + cta("Ready for a website you're proud of?", "Tell us a bit about it and we'll come back with ideas, no obligation.")
)


def product(name, bold, url, lead, feats, who, dark, main_img, gallery, flip):
    txt = (wordmark(name, bold, dark) + p(lead, "line" if dark else "slate") + ul(feats, "#E2E8F0" if dark else "#334155")
           + p(f"<strong>Who it's for:</strong> {who}", "line" if dark else "slate", "medium") + btn(f"Visit {url[8:]} ↗", url, dark))
    body = split(txt, img(main_img), flip) + grid(*[img(g) for g in gallery], minw="14rem")
    return sec(body, "midnight" if dark else None)


pages["products"] = (
    hero("Our products", "Products we build and run ourselves.",
         "Fleet Halo and Plant Safe are compliance platforms that run in the browser on phones, tablets and PCs, work offline and come with a 30-day free trial. Roam365 is our travel eSIM store and iPhone app.")
    + product("Fleet ", "Halo", "https://fleet-halo.co.uk", "HGV maintenance and compliance in one place: every vehicle inspected, every check on record.",
              ["PMI planner by ISO week, with brake test records", "Digital PMI sheets with photos and signatures", "Driver walkaround checks on the phone, offline",
               "Defect tracking, MOT data and recall matching", "Inspection packs ready for DVSA visits"],
              "UK hauliers, own-account fleets, transport managers and garages.", True, "fh-real", ["fh-plan", "fh-pmi", "fh-drv"], False)
    + product("Plant", "Safe", "https://plant-safe.co.uk", "Inspection and maintenance records for machinery, ready for any audit.",
              ["Tablet job sheets with per-machine checklists", "Locked, numbered, signed records as PDF or CSV", "Colour-coded service calendar",
               "Failure trends and repeat-fault flagging", "QR labels and fitter PIN logins"],
              "UK engineering and manufacturing sites working to PUWER, LOLER, ISO 9001 and 45001.", False, "ps-cal", ["ps-job", "ps-rec", "ps-trend"], True)
    + sec(split(wordmark("Roam", "365", False) + p("Travel eSIMs for UK holidaymakers: data in 217 destinations, delivered in seconds, with an iPhone app for Apple Pay, one-tap install and top-ups.")
                + ul(["Online store with Stripe, Apple Pay and Google Pay", "iPhone app with live data balance and top-ups", "Customer accounts and an affiliate programme"])
                + p("<strong>Who it's for:</strong> UK travellers who want to avoid roaming charges and keep their UK number.", s="medium")
                + btn("See how we built it →", "/work/roam365/"), img("site-r365")), "mist")
    + sec(ndw_band("Also from Hosts365", "Next Day Website: budget websites for local businesses"), "mist")
    + cta("Need something built for your business?", "If our products are close but not quite right, we can build a system around how you work.")
)


def case(tag, title, summary, key, link):
    return card(img(key) + eb(tag) + h(3, title) + small(summary) + (f'<!-- wp:paragraph --><p><a href="{link}" rel="noopener"><strong>Visit {link[8:]} ↗</strong></a></p><!-- /wp:paragraph -->' if link.startswith("http") else f'<!-- wp:paragraph --><p><a href="{link}"><strong>Find out more →</strong></a></p><!-- /wp:paragraph -->'))



pages["work"] = (
    hero("Work", "Selected projects", "Websites and software we've designed, built and look after, including our own products and the websites that sell them.")
    + sec(grid(
        case("Our product · Website and iPhone app", "Roam365", "Travel eSIM store for UK holidaymakers: 217 destinations, Stripe and Apple Pay, customer accounts, top-ups, an affiliate programme and an iPhone app.", "site-r365", "/work/roam365/"),
        case("Software · SaaS platform", "Fleet Halo", "HGV maintenance and compliance platform: PMI planning, driver checks, defects and DVSA-ready records for UK fleets.", "fh-real", "/products/"),
        case("Website", "fleet-halo.co.uk", "Fast, search-friendly marketing site with live demo, pricing and free-trial sign-up.", "site-fh", "https://fleet-halo.co.uk"),
        case("Software · SaaS platform", "Plant Safe", "Machinery inspection and maintenance records for engineering sites, with tablet job sheets and audit-ready reports.", "ps-cal", "/products/"),
        case("Website", "plant-safe.co.uk", "Product website with feature tour, AI assistant walkthrough, pricing and trial sign-up.", "site-ps", "https://plant-safe.co.uk"),
        case("Client ecommerce · Bespoke build", "GBS247", "Bespoke online shop for a Middlesbrough car-accessories business: find-your-part vehicle finder, Stripe checkout with cards, Apple Pay and Google Pay, shipping and order tracking, all built around same-day dispatch.", "site-gbs", "https://gbs247.co.uk"),
        case("Client website", "Linter Interiors", "Elegant one-page site for a family-run Wynyard interiors studio: project gallery, four-step process and a consultation enquiry form.", "site-li", "https://linterinteriors.co.uk"), minw="20rem"), "mist")
    + sec(LYNSEY)
    + cta("Want to be next?", "Tell us about your project and we'll show you what's possible.")
)

pages["roam365"] = (
    hero("Our product · Website and iPhone app", "Roam365: a travel eSIM business we built, and run ourselves",
         "Roam365 sells travel data to UK holidaymakers in 217 destinations. Hosts365 designed and built the whole thing, from the online store and customer accounts to the iPhone app with Apple Pay, and we run it day to day.",
         ("Visit roam365.co.uk ↗", "https://roam365.co.uk"))
    + sec(split(eb("The online store") + h(2, "Buy, pay and get your eSIM in under a minute")
                + p("Customers search for their destination, holiday spots like Tenerife included, pick a plan and pay. Their eSIM is ordered from the network automatically and arrives by email within seconds.")
                + ul(["217 destinations with prices that update from the supplier every day", "Data plans and Unlimited day-pass plans, with a safety floor so nothing sells below cost",
                      "Stripe checkout with cards, Apple Pay, Google Pay, PayPal and Klarna", "Destination guides written for UK travellers, built for search"]),
                img("site-r365")), "mist")
    + sec(split(eb("The iPhone app") + h(2, "Apple Pay, one-tap install and live data balance")
                + p("The Roam365 app puts everything in the customer's pocket. It runs on the same system as the website, so prices, orders and accounts are always in step.")
                + ul(["Pay with Apple Pay and Face ID, without leaving the app", "Install the eSIM on the iPhone in one tap, with no QR code to scan",
                      "See data left and expiry date, and top up the same eSIM", "Sign in with a code by email, with no password to forget"]),
                img("r365-app", "h365-plain"), True))
    + sec(wide(eb("Under the bonnet") + h(2, "What we built behind the scenes")) + grid(
        card(h(3, "Supplier integration") + small("Orders, eSIM delivery, usage and top-ups run through the network supplier's API, with webhooks and automatic retries so no order gets stuck.")),
        card(h(3, "Payments") + small("Stripe Checkout on the web and Stripe's native payment sheet in the app, confirmed by webhook and by a second check, so every paid order is fulfilled.")),
        card(h(3, "Customer accounts") + small("Passwordless sign-in by emailed code. Every past order appears automatically, with a one-tap reinstall and top-ups on the same eSIM.")),
        card(h(3, "Affiliate programme") + small("Tiered commission from 10% to 25%, private dashboards for partners, ready-made banners and captions, and tracked discount codes.")),
        card(h(3, "Admin and pricing") + small("A simple back office for orders, refunds, price bands, discount codes and daily backups, with alerts if anything needs attention.")),
        card(h(3, "Privacy and security") + small("A UK GDPR privacy policy, hashed sign-in codes that expire, sign-in tokens kept in the iPhone's Keychain and in-app account deletion.")),
        minw="17rem"), "mist")
    + sec(grid(img("r365-dest"), img("r365-aff"), minw="22rem"))
    + sec(wide(eb("What this means for you") + h(2, "The same skills, applied to your business")
               + p("Roam365 shows what we do for clients: an online shop that takes payment, connects to a supplier's systems and runs itself, plus an iPhone app on top. If you need something similar, from ecommerce to a customer app, we can build it and look after it.")
               + btn("Talk to us about your project →", "/contact/")), "mist")
    + cta("Got an idea for an app or online service?", "Tell us what you have in mind. You'll hear back from the developer, usually within one working day.")
)


def faq(items):
    out = wide(h(2, "Questions people ask"))
    qs = "".join(f'<!-- wp:details --><details class="wp-block-details h365-faq"><summary>{q}</summary><!-- wp:paragraph --><p>{a}</p><!-- /wp:paragraph --></details><!-- /wp:details -->' for q, a in items)
    return out + wide(qs)


def local_page(area, h1, intro, towns, why, proof_cards, faqs, cta_head):
    return (
        hero(f"Web design &amp; software · {area}", h1, intro, ("Tell us about your project →", "/contact/"))
        + sec(wide(h(2, "What we can do for you")) + grid(
            card(h(3, "Business websites") + small("Fast, professional sites that bring in enquiries, built around your business rather than a template.") + '<!-- wp:paragraph --><p><a href="/business/"><strong>For business →</strong></a></p><!-- /wp:paragraph -->'),
            card(h(3, "Online shops") + small("Bespoke ecommerce with card, Apple Pay and Google Pay checkout, delivery options and order tracking.") + '<!-- wp:paragraph --><p><a href="/work/"><strong>See GBS247 →</strong></a></p><!-- /wp:paragraph -->'),
            card(h(3, "Web apps &amp; systems") + small("Booking, job tracking, inspections or records: software that replaces the spreadsheets and paper.") + '<!-- wp:paragraph --><p><a href="/products/"><strong>See our own software →</strong></a></p><!-- /wp:paragraph -->'),
            card(h(3, "Simple sites on a budget") + small("Sole trader or small local business? Our sister service Next Day Website gets you live within 24 hours.") + '<!-- wp:paragraph --><p><a href="https://nextdaywebsite.co.uk" target="_blank" rel="noopener"><strong>Next Day Website ↗</strong></a></p><!-- /wp:paragraph -->'),
            minw="15rem"), "mist")
        + sec(wide(eb("Why local matters") + h(2, why[0]) + p(why[1]) + p(f"<strong>Areas we cover include:</strong> {towns}", s="medium")))
        + sec(wide(h(2, "Recent work")) + grid(*proof_cards, minw="20rem"), "mist")
        + sec(faq(faqs))
        + cta(cta_head, "Tell us what you need. You'll hear back from the developer, usually within one working day.")
    )


pages["web-design-durham"] = local_page(
    "County Durham",
    "Web design and bespoke software in County Durham",
    "Hosts365 is based in Sedgefield. We design, build and look after websites, online shops and web apps for businesses and individuals across County Durham, and you deal directly with the person building it.",
    "Durham City, Sedgefield, Newton Aycliffe, Spennymoor, Bishop Auckland, Ferryhill, Chester-le-Street, Peterlee, Seaham, Consett and the villages in between.",
    ("A developer down the road, not a call centre",
     "Being in County Durham means we can meet you, see how your business actually runs and build around it. It also means that when something needs changing after launch, you know exactly who to ring. Our own products, Fleet Halo and Plant Safe, were built here too, out of years of hands-on health, safety and compliance work in County Durham industry."),
    [case("Software · Built in County Durham", "Fleet Halo", "HGV maintenance and compliance platform used by UK fleets: PMI planning, driver checks, defects and DVSA-ready records.", "fh-real", "/products/"),
     case("Software · Built in County Durham", "Plant Safe", "Machinery inspection and maintenance records for engineering and manufacturing sites, ready for audit.", "ps-cal", "/products/")],
    [("Do you only work with businesses in County Durham?", "No. Most of our clients are in the North East, but we work with businesses across the UK. Being local just makes it easy to meet in person when it helps."),
     ("Can you take over and improve my existing website?", "Yes. We can fix, speed up and modernise an existing site, or rebuild it if that is the better option. We will tell you honestly which makes more sense."),
     ("Do you look after the website once it is live?", "Yes. We handle UK hosting, security updates, backups and changes, so you are never left on your own with it."),
     ("What if I just need a simple website quickly?", "Our sister service, Next Day Website, is built for exactly that: a simple, professional site for local businesses, live within 24 hours.")],
    "Based in County Durham? Let's talk.")

pages["web-design-teesside"] = local_page(
    "Teesside",
    "Web design, online shops and web apps for Teesside businesses",
    "From Middlesbrough to Stockton, Hartlepool and Redcar, we build websites, ecommerce and bespoke web systems for Teesside businesses, and stay on hand once they're live.",
    "Middlesbrough, Stockton-on-Tees, Hartlepool, Redcar, Billingham, Thornaby, Yarm, Ingleby Barwick, Guisborough, Wynyard and Eaglescliffe.",
    ("Recent Teesside projects you can look at today",
     "We have built for businesses right across Teesside, from a Middlesbrough online shop that dispatches the same day to a Wynyard interiors studio. We're based a short drive away in Sedgefield, so meeting up to plan your project is easy."),
    [case("Client ecommerce · Middlesbrough", "GBS247", "Bespoke online shop for a car-accessories business: vehicle part finder, Stripe checkout with Apple Pay and Google Pay, shipping and order tracking.", "site-gbs", "https://gbs247.co.uk"),
     case("Client website · Wynyard", "Linter Interiors", "Elegant site for a family-run interiors studio, with project gallery and consultation enquiries. \"Love my new website... a lot faster than my old website.\"", "site-li", "https://linterinteriors.co.uk")],
    [("Can you build an online shop for my Teesside business?", "Yes. GBS247 in Middlesbrough is a good example: a bespoke shop with a vehicle part finder, card, Apple Pay and Google Pay checkout, delivery options and order tracking."),
     ("Will my website work properly on phones?", "Every site we build is designed for phones first, then tablets and computers, because that is how most local customers will find you."),
     ("Do you help with getting found on Google?", "Yes. Every site is built with the Google basics done properly: fast loading, clear page titles and descriptions, and your business details marked up for search."),
     ("Can you build something more than a website?", "Yes. We build web apps and systems such as booking, job tracking and inspection records, and we run our own software products, Fleet Halo and Plant Safe.")],
    "On Teesside? Tell us about your project.")

pages["web-design-darlington"] = local_page(
    "Darlington",
    "Web design and bespoke web systems in Darlington",
    "We design and build websites, online shops and web apps for Darlington businesses, from sole traders to transport and engineering firms, and look after them once they're live.",
    "Darlington town centre, Newton Aycliffe, Heighington, Hurworth, Middleton St George, Croft-on-Tees and Barnard Castle.",
    ("Built for the kind of businesses Darlington runs on",
     "Darlington has a strong base of transport, logistics and engineering firms, and that is exactly where our own software comes from. Fleet Halo keeps HGV fleets DVSA-ready and Plant Safe keeps machinery inspections audit-ready. If your business needs a website or a system that fits how you actually work, we're a short drive away in Sedgefield."),
    [case("Software · Transport &amp; logistics", "Fleet Halo", "PMI planning, driver walkaround checks, defect tracking and DVSA inspection packs for hauliers and own-account fleets.", "fh-real", "/products/"),
     case("Client ecommerce", "GBS247", "Bespoke online shop with vehicle part finder, Stripe checkout and same-day dispatch built in.", "site-gbs", "https://gbs247.co.uk")],
    [("Do you work with transport and logistics companies?", "Yes, it's an area we know well. Fleet Halo, our HGV maintenance and compliance platform, came out of hands-on compliance work, and we can build websites and systems for operators of any size."),
     ("How long does a website take?", "It depends on the size of the project. A straightforward business website is usually a few weeks from first conversation to launch, and we'll give you a clear timeline before we start."),
     ("Can I update the website myself?", "Yes. We set it up so you can change text and photos easily, and show you how. If you'd rather we did it, we can."),
     ("What if I need something simple and quick?", "Our sister service Next Day Website builds simple, professional sites for local businesses, live within 24 hours.")],
    "In Darlington? Let's talk about your project.")


pages["about"] = (
    hero("About", "Local, independent and hands-on",
         "Hosts365 Web Services is a small North East studio based in Sedgefield, County Durham. No account managers or call centres: you work directly with the developer building your site or system, from first chat to long after launch.")
    + sec(wide(h(2, "Why we're different") + ul(["We build and run our own software products, Fleet Halo and Plant Safe",
                                                  "Real experience of health, safety and compliance, not just code",
                                                  "Plain English, honest advice and no lock-in", "UK hosting, support and backups as standard"])), "mist")
    + cta("Let's talk", "Tell us what you need and we'll come back to you within one working day.")
)

pages["contact"] = (
    hero("Contact", "Start a project", "Tell us a little about what you need and we'll come back to you within one working day.")
    + sec(grid(card(h(3, "Tell us about your project") + '<!-- wp:shortcode -->[contact-form-7 id="f60bc97" title="Common Contact Form"]<!-- /wp:shortcode -->'),
               card(h(3, "Other ways to reach us") + small('<strong>WhatsApp</strong><br><a href="https://wa.me/447356071397" target="_blank" rel="noopener">Send us a message</a>') + small('<strong>Phone</strong><br><a href="tel:07356071397">07356 071397</a>')
                    + small('<strong>Email</strong><br><a href="mailto:admin@hosts365.co.uk">admin@hosts365.co.uk</a>')
                    + small("<strong>Address</strong><br>26 Saddler Drive, Sedgefield, County Durham, TS21 2BF")), minw="28rem"), "mist")
)

titles = {"roam365": "Roam365", "business": "Business", "home-personal": "Home &amp; Personal", "products": "Products", "work": "Work", "about": "About", "contact": "Contact", "web-design-durham": "Web design County Durham", "web-design-teesside": "Web design Teesside", "web-design-darlington": "Web design Darlington"}
for slug, body in pages.items():
    with open(f"{THEME}/page-{slug}.php", "w") as f:
        f.write(f"<?php\n/**\n * Title: Page: {titles[slug]}\n * Slug: hosts365/page-{slug}\n * Categories: hosts365\n * Inserter: false\n */\n?>\n{body}\n")

# Homepage products band with screenshots
def band_card(name, bold, lead, feats, url, key):
    return card(img(key) + wordmark(name, bold, True) + p(lead, "line", "medium") + ul(feats, "#E2E8F0")
                + f'<!-- wp:paragraph --><p><a href="{url}" style="color:#FFFFFF"><strong>Visit {url[8:]} ↗</strong></a></p><!-- /wp:paragraph -->')

band = sec(wide(eb("Our products") + h(2, "We don't just build software for clients. We run our own.", True)
                + p("Fleet Halo and Plant Safe came out of hands-on health, safety and compliance work, and Roam365 sells travel data to UK holidaymakers through its website and iPhone app. All three are live, built with the same skills we bring to your project.", "line"))
           + grid(band_card("Fleet ", "Halo", "HGV maintenance and compliance for UK hauliers, own-account fleets and garages.",
                            ["PMI planner with brake test records", "Driver walkaround checks that work offline", "Defect tracking and DVSA inspection packs"], "https://fleet-halo.co.uk", "fh-real"),
                  band_card("Plant", "Safe", "Inspection and maintenance records for UK engineering and manufacturing sites.",
                            ["Tablet job sheets for PUWER, LOLER and pressure systems", "Locked, signed records ready for ISO audits", "Service calendar and repeat-fault reporting"], "https://plant-safe.co.uk", "ps-cal"),
                  band_card("Roam", "365", "Travel eSIMs for UK holidaymakers, with an iPhone app and Apple Pay.",
                            ["Data in 217 destinations, delivered in seconds", "iPhone app with one-tap install and top-ups", "Stripe, Apple Pay and an affiliate programme"], "https://roam365.co.uk", "site-r365"),
                  minw="20rem"), "midnight")
with open(f"{THEME}/products.php", "w") as f:
    f.write("<?php\n/**\n * Title: Our products band\n * Slug: hosts365/products\n * Categories: hosts365\n */\n?>\n" + band + "\n")
print("built")
