from kit import *
from pages_portal import portal_tour


def clinic_cards():
    """Three photo-style cards: how a connected clinic works."""
    cards = [
        ("Handle bookings",
         ('<img class="cc-photo" src="assets/photos/handle-bookings.jpg" width="726" height="560" loading="lazy" '
          'alt="A clinic receptionist on the phone while a Microsoft Teams call from the Breeze Clinic bookings 1300 number rings">'),
         "<p>Reception answers calls in Microsoft Teams. Patients call one easy-to-remember 1300 or 1800 number, and the clinic’s existing numbers are ported across.</p>"
         "<p>Breeze configures handsets and headsets sourced through Leader before they arrive on site.</p>"
         "<p class='card-meta'>Teams Operator Connect from $3.95 per user per month PAYG inc. GST. Requires Microsoft 365 with Teams Phone.</p>",
         [("teams-calling.html", "View Teams plans"), ("inbound-numbers.html", "Explore 1300 and 1800 numbers"), ("pro-services.html", "Explore handsets, headsets and staging")]),
        ("Send appointment reminders",
         ('<img class="cc-photo" src="assets/photos/appointment-reminder.jpg" width="900" height="693" loading="lazy" '
          'alt="A close-up of hands holding a phone, with an SMS reminder of an appointment tomorrow at 10:00 am and a Reply STOP opt-out">'),
         "<p>The clinic sends appointment reminders by SMS from an easy-to-use portal, using its own sender ID or a dedicated mobile number.</p>"
         "<p class='card-meta'>SMS gateway from $10 per month inc. GST. Every commercial message must include an opt-out under the Spam Act 2003.</p>",
         [("sms-broadcasting.html", "View SMS rates")]),
        ("Keep the clinic online",
         ('<img class="cc-photo" src="assets/photos/clinic-online.jpg" width="1000" height="750" loading="lazy" '
          'alt="A medical centre reception desk with a router on the counter, showing business nbn online and 4G or 5G backup on standby">'),
         "<p>Business nbn<sup>®</sup> connects practice software and telehealth, with a 4G or 5G data SIM in a cellular router ready if the fixed line drops.</p>"
         "<p class='card-meta'>SMB nbn<sup>®</sup> plans from $99 per month inc. GST with unlimited data.</p>",
         [("business-nbn.html", "View nbn® plans"), ("mobile-data.html", "View backup data SIM plans")]),
    ]
    out = '<div class="clinic-cards">'
    for title, art, text, links in cards:
        li = "".join(f'<li><a href="{h}">{E(t)}</a></li>' for h, t in links)
        out += f'<article class="clinic-card"><div class="cc-media">{art}</div><div class="cc-body"><h3>{E(title)}</h3>{text}<ul class="cc-links">{li}</ul></div></article>'
    return out + "</div>"


OUTAGE_NOTE = note("<strong>Plan for outages.</strong> nbn<sup>®</sup> services do not work during a power failure, and Teams calling relies on the internet connection. Talk to us about battery backup and mobile options so the clinic can still reach 000.")


def home():
    hero_art = (f'<div class="hero-devices">{m_portal("portal.breezeconnect.com.au")}'
                f'<div class="hero-call">{m_teams_call("Breeze Clinic bookings", "1300 number", "Reception")}</div></div>')
    stack_cards = [
        ("connectivity", "Connectivity", "Business-grade internet from entry-level nbn<sup>®</sup> to symmetrical enterprise fibre, with mobile data for backup.",
         [("business-nbn.html", "Business nbn®"), ("business-nbn.html#enterprise", "Enterprise Ethernet fibre"), ("business-nbn.html#opticomm", "OptiComm fibre"), ("mobile-data.html", "4G and 5G mobile data")]),
        ("voice", "Voice", "Cloud phone systems and SIP trunking on month-to-month terms, with PAYG and unlimited calling options.",
         [("3cx-hosted.html", "BreezeCX hosted 3CX"), ("hosted-pbx.html", "Hosted PBX"), ("sip-trunks.html", "SIP trunks"), ("wholesale-voip.html", "Wholesale VoIP")]),
        ("teams", "Microsoft Teams", "Add Australian business numbers to Microsoft Teams, per user or per channel, and equip meeting rooms.",
         [("teams-calling.html", "Teams Operator Connect"), ("teams-calling.html#direct-routing", "Teams Direct Routing"), ("teams-rooms.html", "Microsoft Teams Rooms")]),
        ("numbers", "Numbers and messaging", "National inbound numbers, hosted fixed and mobile numbers, and SMS broadcasting your customers can manage themselves.",
         [("inbound-numbers.html", "1300 and 1800 numbers"), ("inbound-numbers.html#hosting", "Fixed and mobile number hosting"), ("sms-broadcasting.html", "SMS broadcasting")]),
        ("hardware", "Hardware and deployment", "Source handsets and headsets through Leader, and let Breeze stage and configure the system before it ships.",
         [("https://leadersystems.com.au/", "Hardware through Leader"), ("pro-services.html", "Pre-configuration and pro services"), ("3cx-phone-system.html", "3CX phone system licensing")]),
    ]
    stack = '<div class="stack-carousel" data-carousel><div class="stack-track" id="stack-track" role="region" aria-label="Breeze services" tabindex="0">'
    for photo, t, d, links in stack_cards:
        li = "".join(f'<li><a href="{h}"><span>{E(x)}</span></a></li>' for h, x in links)
        stack += (f'<article class="stack-card"><figure class="stack-photo"><img src="assets/photos/stack-{photo}.jpg" width="800" height="500" alt="" loading="lazy" decoding="async"></figure>'
                  f'<h3>{t}</h3><p>{d}</p><ul class="service-links">{li}</ul></article>')
    stack += ('<article class="stack-card stack-card-cta"><h3>Not sure which services fit?</h3>'
              '<p>Bring us the customer brief. Our presales team will help you design the solution and the quote.</p>'
              f'{btn("contact.html#enquiry", "Talk to presales", "light")}</article></div>'
              '<div class="carousel-nav" data-carousel-nav>'
              f'<button type="button" class="carousel-btn carousel-btn--prev" data-carousel-prev aria-label="Previous services" aria-controls="stack-track">{ui("arrow")}</button>'
              f'<button type="button" class="carousel-btn" data-carousel-next aria-label="Next services" aria-controls="stack-track">{ui("arrow")}</button></div></div>')

    body = f'''
<section class="hero hero--photo"><div class="container hero-inner">
<figure class="hero-photo"><img src="assets/hero-reception-clean-2000.jpg" srcset="assets/hero-reception-clean-1000.jpg 1000w, assets/hero-reception-clean-2000.jpg 2000w, assets/hero-reception-clean-2880.jpg 2880w" sizes="(max-width: 640px) 100vw, (max-width: 1368px) 1368px, 100vw" width="2880" height="1097" alt="A smiling clinic receptionist wearing a headset takes a call at the front desk" fetchpriority="high"></figure>
<div class="hero-copy"><p class="eyebrow">Australian channel-only telco</p>
<h1>Keep your customer’s IT and telco <span>together.</span></h1>
<p class="lead">When another provider supplies the phones or internet, they get a foot in the door. Breeze gives Australian IT resellers and MSPs the connectivity, voice and Microsoft Teams calling to be the one partner for the lot.</p>
<div class="hero-actions">{btn("become-a-partner.html", "Become a partner")}{btn("#stack", "Explore the service stack", "ghost", False)}</div>
<p class="hero-secondary">Scoping a customer now? <a href="contact.html#enquiry">Talk to presales</a></p></div>
<!-- Hero UI: decorative glass windows, animated in styles.css ("Homepage hero: animated glass windows") -->
<div class="hero-ui" aria-hidden="true">
<div class="hu-float hu-float--portal"><div class="hu-glass hu-portal"><p class="hu-title">Breeze partner portal</p>
<ul><li><span>nbn® Pro 100</span><span class="hu-pill"><span class="hu-pending">Pending</span><span class="hu-active">Active</span></span></li><li><span>Teams Calling</span><span class="hu-pill"><span class="hu-pending">Pending</span><span class="hu-active">Active</span></span></li><li><span>SMS Gateway</span><span class="hu-pill"><span class="hu-pending">Pending</span><span class="hu-active">Active</span></span></li></ul></div></div>
<div class="hu-float hu-float--call"><div class="hu-glass hu-call"><span class="hu-app">T</span>
<div class="hu-text"><p class="hu-state"><span class="hu-ringing">Incoming call</span><span class="hu-connected">Connected <span class="hu-timer"><span>0:00<br>0:01<br>0:02<br>0:03<br>0:04<br>0:05<br>0:06<br>0:07<br>0:08</span></span></span></p>
<p class="hu-name">Breeze Clinic bookings</p><p class="hu-meta">1300 number · Reception</p></div>
<span class="hu-action"><span class="hu-answer"><svg class="icon"><use href="#i-phone"/></svg></span><span class="hu-wave"><i></i><i></i><i></i><i></i></span></span></div></div>
</div>

</div></section>

<section class="section" id="portal"><div class="container container--tour"><div class="section-head"><span class="accent-bar"></span><p class="eyebrow">Partner portal</p><h2>Take a tour of the Breeze Partner Portal</h2></div>
{portal_tour()}</div></section>

<section class="proof" aria-label="About Breeze Connect"><div class="container"><ul class="proof-list">
<li>{feat("f-flag")}<span><strong>100% Australian owned</strong>Head office in Adelaide, South Australia</span></li>
<li>{feat("f-shield")}<span><strong>Channel only</strong>No direct sales to your customers</span></li>
<li>{feat("f-headset")}<span><strong>Local technical support</strong>Australian-based engineers</span></li>
<li>{feat("f-link")}<span><strong>Powered by Leader</strong>Telco and hardware from one group</span></li>
</ul></div></section>

{section(stack, "stack", "stack", ("The Breeze service stack", "Everything your customer’s site needs, on one partner account", "Sell a single service or the whole stack. Every service links straight to its plans and Critical Information Summary."))}

{section(clinic_cards() + OUTAGE_NOTE + f'<div class="center-actions">{btn("connected-clinic.html", "See the full clinic solution")}{btn("contact.html#enquiry", "Talk to presales about this design", "ghost", False)}</div>',
         "clinic", "scenario", ("How it fits together", "How a <span class=hl>connected clinic</span> works", "See how a clinic handles bookings, reminds patients about appointments and stays online."))}

{section(features([
    ("f-shield", "Your customer stays yours", "Breeze is channel only and does not sell direct. You own the relationship, the design and the managed service."),
    ("f-doc", "We carry the telco admin", "Breeze handles the legal, compliance and debt risk that comes with being a telco, so you can focus on growing your business."),
    ("f-link", "One group for telco and hardware", "Breeze is powered by Leader, so you can source the services, handsets and headsets for a project from one Australian group."),
    ("f-calendar-check", "No lock-in contracts", "Services have a one-month minimum term. Your customers stay because the service is good, not because a contract says so."),
], 4) + f'<p class="center-actions">{btn("partners.html", "Why partners choose Breeze", "ghost", True)}</p>', "why", "why", ("Why partners choose Breeze", "Built for the channel, not in competition with it", ""))}


{section(deal_cards([
    dict(media=mock(m_teams_call("Breeze Clinic bookings", "1300 number", "Reception"), "teal", "Mock-up: a call ringing in Microsoft Teams"), cat="Microsoft Teams",
         title="Teams Operator Connect from $3.95 per user", text="<p>Pay as you go, inc. GST, excluding call charges. Unlimited plan $21.95 per user per month inc. GST. Calls to 1800 numbers included, with a one-month minimum term.</p>",
         fine="Requires Microsoft 365 with Teams Phone.", href="teams-calling.html", cta="View Teams plans"),
    dict(media=mock(m_portal("portal.breezeconnect.com.au"), "blue", "Mock-up: the Breeze partner portal"), cat="Partners",
         title="Run Breeze in your own business first", text="<p>Not-for-resale plans let your team use the service before selling it. SIP trunking NFR starts at $0 per month for 2 lines, and Teams Direct Routing NFR is $0 per month (inc. GST, excluding call charges).</p>",
         fine="Ask the partner team about eligibility.", href="partners.html#nfr", cta="See NFR plans"),
    dict(media=mock(m_boxes(), "navy", "Mock-up: staged hardware ready to ship"), cat="Pro services",
         title="Phones staged and tested before they ship", text="<p>Breeze pre-configures handsets and headsets sourced through Leader, so your technicians arrive on site with a working system.</p>",
         fine="Packages for 1 to 100 handsets.", href="pro-services.html", cta="Explore pro services"),
]) + '<p class="fine-print center">Prices from Breeze Connect Critical Information Summaries. Speak to the partner team about partner pricing and terms.</p>',
         "offer", "offer", ("Current offers", "Start with Teams calling, or try Breeze in your own office", ""))}

{section(getting_started(), "start", "start", ("Getting started", "From first call to first customer in three steps", ""))}
'''
    return page("home", "Breeze Connect | Australian channel-only telco for IT resellers and MSPs",
                "Breeze Connect is a 100% Australian-owned, channel-only telco powered by Leader. Resell business nbn, SIP trunks, hosted 3CX, Microsoft Teams Calling, 1300 numbers and SMS under one partner account.",
                body)


def getting_started():
    return f'''<ol class="steps">
<li><span class="step-num">1</span>{feat("f-handshake")}<h3>Apply to become a partner</h3><p>Tell us about your business and the customers you support. The partner team will be in touch.</p></li>
<li><span class="step-num">2</span>{feat("f-portal")}<h3>Get portal access and training</h3><p>Set up your partner portal account and get your team trained through Leader Academy.</p></li>
<li><span class="step-num">3</span>{feat("f-calendar-check")}<h3>Move your first customer</h3><p>Plan the migration with our local team, from number porting to cutover.</p></li>
</ol>
<div class="center-actions">{btn("become-a-partner.html", "Become a partner")}<a class="text-link" href="contact.html#enquiry">Or talk to presales first</a></div>'''
