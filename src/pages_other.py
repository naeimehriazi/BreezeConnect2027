from kit import *
from pages_home import clinic_cards, OUTAGE_NOTE, getting_started

INTERESTS = ["SIP trunks", "BreezeCX hosted 3CX", "Hosted PBX", "Microsoft Teams Calling", "Microsoft Teams Rooms", "Wholesale VoIP",
             "Business nbn® and fibre", "4G and 5G mobile data", "1300 and 1800 numbers", "SMS broadcasting", "Pro services"]


def enquiry_form(form_id="enquiry-form", subject="Partner enquiry"):
    boxes = "".join(f'<label class="check"><input type="checkbox" name="interest" value="{E(i)}"><span>{E(i)}</span></label>' for i in INTERESTS)
    return f'''<form class="enquiry" id="{form_id}" data-mailto="help@breezeconnect.com.au" data-subject="{E(subject)}" novalidate>
<div class="form-grid">
<label>Company name<span aria-hidden="true">*</span><input name="company" required autocomplete="organization"></label>
<label>Contact person<span aria-hidden="true">*</span><input name="name" required autocomplete="name"></label>
<label>Email<span aria-hidden="true">*</span><input name="email" type="email" required autocomplete="email"></label>
<label>Mobile<span aria-hidden="true">*</span><input name="mobile" type="tel" required autocomplete="tel"></label>
</div>
<fieldset><legend>I’m interested in</legend><div class="check-grid">{boxes}</div></fieldset>
<label>Extra details<textarea name="details" rows="4" placeholder="Tell us about your business or the customer you are scoping"></textarea></label>
<p class="form-error" role="alert" hidden>Please complete the required fields.</p>
<button class="btn btn-primary" type="submit">Send enquiry{ui("arrow")}</button>
<p class="fine-print">Sending opens your email app with the enquiry addressed to help@breezeconnect.com.au.</p>
</form>'''


# ---------------------------------------------------------------- Connected clinic
def clinic():
    hero = page_hero("Use case", "How a connected clinic works",
                     "See how a health clinic handles bookings, reminds patients about appointments and stays online, using six Breeze services on one partner account.",
                     [btn("#plan", "Explore the clinic"), btn("contact.html#enquiry", "Talk to presales", "ghost", False)],
                     m_sms(), [("connected-clinic.html", "Connected clinic")], "teal")
    cards = section(clinic_cards() + OUTAGE_NOTE, "clinic", "how", ("Three jobs, one partner", "Bookings, reminders and connectivity", ""))
    items = [("nbn", "1", "Business nbn<sup>®</sup>", "Fast, reliable internet for practice software and telehealth. SMB plans from $99 per month inc. GST, unlimited data.", "business-nbn.html", "nbn® plans"),
             ("teams", "2", "Teams Operator Connect", "Reception and practitioners take calls in Microsoft Teams. From $3.95 per user per month PAYG inc. GST. Requires Microsoft 365 with Teams Phone.", "teams-calling.html", "Teams plans"),
             ("inbound", "3", "1300 or 1800 number", "One easy-to-remember bookings number, with the clinic’s existing numbers ported across.", "inbound-numbers.html", "Inbound numbers"),
             ("sms", "4", "SMS broadcasting", "Appointment reminders by text. Gateway from $10 per month inc. GST. Every message needs an opt-out under the Spam Act 2003.", "sms-broadcasting.html", "SMS rates"),
             ("backup", "5", "4G or 5G data backup", "A data-only SIM in a cellular router provides a second path if the fixed connection drops.", "mobile-data.html", "Data SIM plans"),
             ("hardware", "6", "Handsets, headsets and staging", "Hardware sourced through Leader, configured by Breeze before it arrives on site.", "pro-services.html", "Pro services")]
    li = "".join(f'<li><button type="button" class="scenario-item" data-target="{k}" aria-pressed="false"><span class="num">{n}</span><span><strong>{t}</strong>{d}</span></button><a href="{h}">{E(l)}</a></li>' for k, n, t, d, h, l in items)
    plan_svg = '''<svg viewBox="0 0 560 400"><rect x="10" y="10" width="540" height="380" rx="18" class="plan-outline"/>
<rect x="30" y="30" width="250" height="170" rx="10" class="room"/><text x="48" y="58" class="room-label">Reception</text>
<rect x="300" y="30" width="230" height="110" rx="10" class="room"/><text x="318" y="58" class="room-label">Consult room 1</text>
<rect x="300" y="160" width="230" height="110" rx="10" class="room"/><text x="318" y="188" class="room-label">Consult room 2</text>
<rect x="30" y="220" width="250" height="150" rx="10" class="room"/><text x="48" y="248" class="room-label">Waiting area</text>
<rect x="300" y="290" width="230" height="80" rx="10" class="room room-comms"/><text x="318" y="318" class="room-label">Comms cabinet</text>
<rect x="70" y="120" width="170" height="26" rx="6" class="desk"/><rect x="340" y="90" width="90" height="22" rx="5" class="desk"/><rect x="340" y="220" width="90" height="22" rx="5" class="desk"/>
<g class="chairs"><circle cx="70" cy="300" r="9"/><circle cx="100" cy="300" r="9"/><circle cx="130" cy="300" r="9"/><circle cx="160" cy="300" r="9"/><circle cx="190" cy="300" r="9"/></g>
<g class="hotspot" data-hotspot="nbn"><circle cx="380" cy="340" r="17"/><text x="380" y="346" text-anchor="middle">1</text></g>
<g class="hotspot" data-hotspot="teams"><circle cx="155" cy="105" r="17"/><text x="155" y="111" text-anchor="middle">2</text></g>
<g class="hotspot" data-hotspot="inbound"><circle cx="230" cy="75" r="17"/><text x="230" y="81" text-anchor="middle">3</text></g>
<g class="hotspot" data-hotspot="sms"><circle cx="230" cy="290" r="17"/><text x="230" y="296" text-anchor="middle">4</text></g>
<g class="hotspot" data-hotspot="backup"><circle cx="450" cy="340" r="17"/><text x="450" y="346" text-anchor="middle">5</text></g>
<g class="hotspot" data-hotspot="hardware"><circle cx="470" cy="100" r="17"/><text x="470" y="106" text-anchor="middle">6</text></g></svg>'''
    plan = section(f'<div class="scenario-layout"><div class="clinic-plan" aria-hidden="true">{plan_svg}</div><ol class="scenario-list">{li}</ol></div>',
                   "alt", "plan", ("Floor plan", "Where each service fits", "Select a service to see where it sits in the clinic."))
    body = hero + cards + plan + cta_band("Scoping a clinic or practice?", "Bring us the brief. Our presales team will help you design the services, hardware and quote.")
    return page("connected-clinic", "How a connected clinic works | Breeze Connect",
                "A connected health clinic use case: Teams calling, 1300 numbers, SMS reminders, business nbn and 4G/5G backup from Breeze Connect.", body, "usecases")


# ---------------------------------------------------------------- Partners
def partners():
    hero = page_hero("Partners", "Our promise to IT resellers and MSPs",
                     "You bring the customer. Breeze brings Australian telco services, local technical support and access to Leader’s hardware distribution.",
                     [btn("become-a-partner.html", "Become a partner"), btn("contact.html#enquiry", "Talk to the partner team", "ghost", False)],
                     m_portal("portal.breezeconnect.com.au"), [("partners.html", "Partners")], "teal")
    why = section(features([("f-shield", "No direct sales", "Breeze sells through partners. You own the customer relationship, scope the project and decide how to deliver your managed services."),
                            ("f-flag", "100% Australian owned", "Breeze Connect is powered by Leader, so you work with one Australian group across voice, connectivity and hardware."),
                            ("f-headset", "Local technical support", "Bring service questions to the Australian Breeze team, or open a ticket for a live issue."),
                            ("f-doc", "We carry the telco admin", "Breeze handles the legal, compliance and debt risk that comes with being a telco."),
                            ("f-calendar-check", "No lock-in contracts", "Services have a one-month minimum term."),
                            ("f-truck", "Hardware through Leader", "Quote the phones, headsets and meeting room gear alongside the service.")]),
                  "", "why", ("Why partner with Breeze", "Built for the channel, not in competition with it", ""))
    pf = "".join(f'<li>{ui("check")}<span>{E(x)}</span></li>' for x in ["Easy nbn® ordering", "Create SIP trunks", "Order Teams calling", "Inbound services", "SMS portal", "View call records", "Plan change flexibility", "View service status", "Billing and invoice management", "Secured MFA login"])
    portal = f'''<section class="section portal" id="portal"><div class="container portal-inner"><div><span class="accent-bar"></span><p class="eyebrow">Partner portal</p><h2>Be in complete control</h2>
<p>The Breeze partner portal puts ordering, changes, numbers and billing in your hands.</p><ul class="feature-list">{pf}</ul>
<div class="portal-actions"><a class="btn btn-light" href="partner-portal.html#tour">Take the portal tour{ui("arrow")}</a><button type="button" class="btn btn-ghost" data-play="portal-video">{ui("play")}Watch the portal demo</button><a class="text-link" href="https://portal.breezeconnect.com.au/">Partner login</a></div></div>
<div>{portal_video()}</div></div></section>'''
    nfr = section(table(["NFR plan", "Per month (inc. GST)", "Document"],
                        [["SIP trunking NFR, 2 lines", "$0", cis("breezeconnectsiptrunkingnfr-cis.pdf", "CIS")], ["SIP trunking NFR, 4 lines", "$9", cis("breezeconnectsiptrunkingnfr-cis.pdf", "CIS")],
                         ["Teams Direct Routing NFR, 1 channel", "$0", cis("breezeconnectteamsdirectroutingnfr-cis.pdf", "CIS")]], "",
                        "Excluding call charges. Ask the partner team about eligibility.") + btn("contact.html#enquiry", "Ask about NFR plans", "ghost", False),
                  "alt", "nfr", ("NFR plans", "Run Breeze in your own business first", "Not-for-resale plans let your team use the service before selling it."))
    start = section(getting_started(), "start", "start", ("Getting started", "From first call to first customer in three steps", ""))
    train = section(features([("f-book" if False else "f-doc", "Leader Academy", "Training for your team through the Leader partner enablement program."),
                              ("f-pin", "Leader Experience Centres", "See live, running products in person or remotely."),
                              ("f-people", "Presales support", "Talk through a customer design with the Breeze team before you quote.")]) +
                    '<p class="center-actions"><a class="btn btn-ghost" href="https://leadersystems.com.au/become-a-reseller/">Become a Leader reseller</a></p>',
                    "", "training", ("Training and enablement", "Support for your team", ""))
    body = hero + why + portal + nfr + start + train + cta_band()
    return page("partners", "Partner with Breeze Connect | Channel-only telco", "Why Australian IT resellers and MSPs partner with Breeze Connect: channel only, powered by Leader, local support and a self-service partner portal.", body)


def become():
    hero = page_hero("Partners", "Become a Breeze partner",
                     "Start a partner enquiry and the Breeze partner team will be in touch. Existing partners can sign in to the portal.",
                     [btn("#enquiry", "Start your enquiry"), btn("https://portal.breezeconnect.com.au/", "Partner login", "ghost", False)],
                     m_portal("portal.breezeconnect.com.au"), [("become-a-partner.html", "Become a partner")], "blue")
    form = section(f'''<div class="form-layout"><div class="form-card">{enquiry_form("partner-form", "Breeze partner enquiry")}</div>
<aside class="form-aside"><h3>What happens next</h3><ol class="mini-steps"><li>The partner team reviews your enquiry.</li><li>We call to discuss your business and customers.</li><li>You get portal access and training.</li></ol>
<h3>Speak to the team</h3><p>For general and billing enquiries, call <a href="tel:1300127339">1300 127 339</a> during business hours.</p></aside></div>''',
                   "", "enquiry", ("Partner enquiry", "Tell us about your business", ""))
    return page("become-a-partner", "Become a partner | Breeze Connect", "Start a Breeze Connect partner enquiry. Channel-only telco services for Australian IT resellers and MSPs.", hero + form)


def contact():
    branches = [("Adelaide, SA head office", "165–187 Franklin St, Adelaide SA 5000", "08 8112 6000"),
                ("Salisbury, QLD branch", "637 Toohey Road, Salisbury QLD 4107", "07 3151 6000"),
                ("Lidcombe, NSW branch", "Unit 2, 42–44 Boorea Street, Lidcombe NSW 2141", "02 7903 5000"),
                ("Osborne Park, WA branch", "39 King Edward Road, Osborne Park WA 6017", "08 6369 6000"),
                ("Clayton South, VIC branch", "37–53 Whiteside Rd, Clayton South VIC 3169", "03 9037 3000")]
    br = "".join(f'<article class="branch">{ui("pin")}<div><h3>{E(n)}</h3><p>{E(a)}</p><a href="tel:{t.replace(" ", "")}">{t}</a></div></article>' for n, a, t in branches)
    hero = page_hero("Contact", "Contact Breeze Connect",
                     "Talk to the partner team, get technical support or find your local branch. Our team is available during business hours for general and billing enquiries.",
                     [btn("#enquiry", "Make an enquiry"), btn("tel:1300127339", "Call 1300 127 339", "ghost", False)],
                     m_teams_call("Breeze partner team", "1300 127 339", "Adelaide"), [("contact.html", "Contact")], "blue")
    ways = section(f'''<div class="contact-cards">
<a class="contact-card" href="tel:1300127339">{feat("f-handset")}<b>Give us a call</b><span>1300 127 339</span></a>
<a class="contact-card" href="https://help.breezeconnect.com.au/support/login">{feat("f-headset")}<b>Visit the help centre</b><span>help.breezeconnect.com.au</span></a>
<a class="contact-card" href="mailto:help@breezeconnect.com.au">{feat("f-mail")}<b>Send us a message</b><span>help@breezeconnect.com.au</span></a></div>''', "tight")
    form = section(f'<div class="form-layout"><div class="form-card">{enquiry_form()}</div><aside class="form-aside"><h3>Business hours</h3><p>Monday to Friday, 9:00 am to 5:30 pm (Adelaide time).</p><h3>Existing service issue?</h3><p><a href="support.html">Visit the support centre</a> or open a ticket in the help centre.</p></aside></div>',
                   "alt", "enquiry", ("Enquiry", "Get in touch today", "Include your company name, contact details and the services you are interested in."))
    brs = section(f'<div class="branch-grid">{br}</div>', "", "branches", ("Branches", "National branch locations", ""))
    return page("contact", "Contact us | Breeze Connect", "Contact Breeze Connect: 1300 127 339, help@breezeconnect.com.au and branch locations across Australia.", hero + ways + form + brs)


def support():
    hero = page_hero("Support", "Support centre",
                     "Report a service issue, check a ticket, plan a migration or find the configuration guide for your service.",
                     [btn("https://help.breezeconnect.com.au/support/login", "New support ticket"), btn("#migration", "Migration checklist", "ghost", False)],
                     m_ticket(), [("support.html", "Support")], "teal")
    cards = [("https://help.breezeconnect.com.au/support/login", "f-headset", "Help centre and tickets", "Open or check a ticket and search the knowledge base."),
             ("https://get.teamviewer.com/breezeconnect", "f-portal", "Remote support session", "Start a TeamViewer session with a Breeze engineer."),
             ("https://status.breezeconnect.com.au/", "f-chart", "Breeze service status", "Check the live status of Breeze services."),
             ("https://www.nbnco.com.au/support/network-status", "f-globe", "nbn® network status", "Check nbn co outages for a customer’s area."),
             ("https://paymybill.breezeconnect.com.au/", "f-doc", "Pay my bill", "Pay a Breeze Connect invoice online."),
             ("policies.html", "f-shield", "Policies and CIS documents", "Critical Information Summaries, terms and consumer assistance.")]
    cc = "".join(f'<a class="contact-card" href="{h}">{feat(i)}<b>{E(t)}</b><span>{E(d)}</span></a>' for h, i, t, d in cards)
    s1 = section(f'<div class="contact-cards cols-3">{cc}</div>', "", "help", ("Service support", "Get help with a live service", ""))
    checklist = [("Inventory the existing services", "List addresses, numbers, number ranges and services sharing each line. Check for fax, alarm or other equipment that needs a separate plan."),
                 ("Confirm ownership and authority", "Match carrier account details against a recent bill. For a number port, get the customer’s signed Porting Authority Form."),
                 ("Prepare the destination", "Confirm the voice platform, Breeze trunk or Teams destination and the target user for each number. Record the call routing."),
                 ("Stage and test the equipment", "Configure phones, headsets and routers. Test the replacement access service and the 4G or 5G failover."),
                 ("Agree the cutover window", "Schedule the port with the customer and plan what happens to calls during the cutover.")]
    cl = "".join(f'<li><label class="cl-item"><input type="checkbox" data-key="mig-{i}"><span><b>{E(t)}</b><small>{E(d)}</small></span></label></li>' for i, (t, d) in enumerate(checklist))
    moving = f'''<div class="feature-grid cols-3">
<article class="feature">{feat("f-headset")}<h3>Calling into Microsoft Teams</h3><p>Identify the tenant, Teams Phone licences, users, numbers, queues and reception arrangements, then choose Operator Connect or Direct Routing.</p><a href="teams-calling.html#compare">Compare Teams options</a></article>
<article class="feature">{feat("f-handset")}<h3>A phone system or SIP trunk</h3><p>Map extensions and inbound call flows. Decide whether to replace the PBX with BreezeCX or keep a compatible system on a SIP trunk.</p><a href="sip-trunks.html">SIP trunks</a> · <a href="3cx-hosted.html">BreezeCX</a></article>
<article class="feature">{feat("f-router")}<h3>A site’s internet connection</h3><p>Check address availability, the current access type and any voice services tied to the line. Size the new link and check mobile coverage for backup.</p><a href="business-nbn.html">Business nbn<sup>®</sup></a></article></div>'''
    mig = section(moving + f'<div class="checklist-card"><h3>Customer migration checklist</h3><p class="fine-print">Tick each item as you prepare. Progress is saved in this browser.</p><ol class="checklist">{cl}</ol></div>' +
                  f'<p class="center-actions">{btn("contact.html#enquiry", "Discuss a migration")}</p>',
                  "alt", "migration", ("Migration and number porting", "Plan the move to Breeze", "Gather the service details, prepare the replacement connection and agree on a cutover window before moving live numbers."))
    return page("support", "Support centre | Breeze Connect", "Breeze Connect support: help centre tickets, remote support, service status, and a migration and number porting checklist for partners.", hero + s1 + mig)


def policies():
    groups = [("connectivity", "Connectivity", [
        ("breeze-lite-nbn-cis-072024.pdf", "Breeze Lite nbn®"), ("breeze-smb-nbn-cis-072024.pdf", "Breeze SMB nbn®"), ("breeze-pro-nbn-cis-072024.pdf", "Breeze Pro nbn®"),
        ("breeze-premium-nbn-cis-072024.pdf", "Breeze Premium nbn®"), ("breeze-fw-nbn-cis.pdf", "Breeze Fixed Wireless nbn®"),
        ("opticomm-lite-cis-092024.pdf", "Opti Lite"), ("opticomm-pro-cis-092024.pdf", "Opti Pro"), ("opticomm-smb-cis-092024.pdf", "Opti SMB"),
        ("breeze-fibre-nbn-ee-cis-low-cos-cbd-reg-1-3-012025.pdf", "Enterprise Ethernet, low CoS, CBD, regions 1 to 3"),
        ("breeze-fibre-nbn-ee-cis-low-cos-cbd-reg-4-012025.pdf", "Enterprise Ethernet, low CoS, CBD, region 4"),
        ("breeze-fibre-nbn-ee-cis-low-cos-1-3-reg-1-3-012025.pdf", "Enterprise Ethernet, low CoS, zones 1 to 3, regions 1 to 3"),
        ("breeze-fibre-nbn-ee-cis-low-cos-1-3-reg-4-012025.pdf", "Enterprise Ethernet, low CoS, zones 1 to 3, region 4"),
        ("ee-high-cos-cbd-reg-1.pdf", "Enterprise Ethernet, high CoS, CBD, region 1"), ("ee-high-cos-cbd-reg-2.pdf", "Enterprise Ethernet, high CoS, CBD, region 2"),
        ("ee-cis-high-cos-cbd-reg-3.pdf", "Enterprise Ethernet, high CoS, CBD, region 3"), ("ee-high-cos-cbd-reg-4.pdf", "Enterprise Ethernet, high CoS, CBD, region 4")]),
        ("voice", "Voice", [("breeze-3cx-hosted-ultd.pdf", "BreezeCX hosted 3CX Unlimited"), ("breeze-3cx-hosted-payg.pdf", "BreezeCX hosted 3CX PAYG"),
                            ("breezeconnecthostedpbxpayg-cis.pdf", "Hosted PBX PAYG"), ("breezeconnecthostedpbxunlimited-cis.pdf", "Hosted PBX Unlimited"),
                            ("breezeconnectsiptrunkingpayg-cis.pdf", "SIP trunking PAYG"), ("breezeconnectsiptrunkingunlimited-cis.pdf", "SIP trunking Unlimited"),
                            ("breezeconnectsiptrunkingplus-cis.pdf", "SIP trunking PLUS"), ("breezeconnectmobilepacksforplus-cis.pdf", "Mobile packs for PLUS plans"),
                            ("breezeconnectsiptrunkingnfr-cis.pdf", "SIP trunking NFR")]),
        ("teams", "Microsoft Teams", [("breezeconnectteamsocpayg-cis.pdf", "Teams Operator Connect PAYG"), ("breezeconnectteamsocunlimited-cis.pdf", "Teams Operator Connect Unlimited"),
                                      ("breezeconnectteamsdirectroutingpayg-cis.pdf", "Teams Direct Routing PAYG"), ("breezeconnectteamsdirectroutingunlimited-cis.pdf", "Teams Direct Routing Unlimited"),
                                      ("breezeconnectteamsdirectroutingnfr-cis.pdf", "Teams Direct Routing NFR")]),
        ("numbers", "Numbers and messaging", [("breezeconnectnumberhosting13001800-cis.pdf", "Number hosting, 1300 and 1800"), ("breezeconnectnumberhostingfixed-cis.pdf", "Number hosting, fixed numbers"),
                                              ("breezeconnectnumberhostingmobileau-cis.pdf", "Number hosting, Australian mobile numbers"), ("breezeconnect-sms-broadcasting.pdf", "SMS broadcasting")])]
    out = ""
    for gid, gname, docs in groups:
        items = "".join(f'<li>{cis(f, t)}</li>' for f, t in docs)
        out += f'<div class="doc-group" id="{gid}"><h3>{gname}</h3><ul class="doc-list">{items}</ul></div>'
    hero = page_hero("Policies", "Policies and Critical Information Summaries",
                     "Find the Critical Information Summary for every Breeze Connect plan, plus our terms and consumer assistance information.",
                     [btn("#documents", "Browse CIS documents"), btn("contact.html", "Contact us", "ghost", False)],
                     m_flow([("m-doc", "Plan"), ("m-info", "Key terms"), ("m-check" if False else "m-book", "Your customer")]), [("policies.html", "Policies")], "navy")
    docs = section(out, "", "documents", ("Critical Information Summaries", "CIS documents by service", "Each summary sets out the plan’s price, inclusions, minimum term and key conditions."))
    terms = section(f'''<div class="contact-cards">
<a class="contact-card" href="https://breezeconnect.com.au/our-policies-and-terms/">{feat("f-doc")}<b>Terms and policies</b><span>Standard Form of Agreement and other policies</span></a>
<a class="contact-card" href="https://breezeconnect.com.au/our-policies-and-terms/">{feat("f-people")}<b>Complaints and financial hardship</b><span>How to raise a complaint or ask for help</span></a>
<a class="contact-card" href="contact.html">{feat("f-mail")}<b>Questions about a plan?</b><span>Call 1300 127 339 or email help@breezeconnect.com.au</span></a></div>''',
                    "alt", "terms", ("Terms", "Terms and consumer assistance", ""))
    return page("policies", "Policies and Critical Information Summaries | Breeze Connect", "Critical Information Summaries for Breeze Connect nbn, Enterprise Ethernet, SIP, hosted voice, Teams calling, number hosting and SMS plans.", hero + docs + terms)


def about():
    hero = page_hero("About", "About Breeze Connect",
                     "We supply voice, connectivity and collaboration services through Australian channel partners, backed by Leader hardware distribution.",
                     [btn("become-a-partner.html", "Become a partner"), btn("contact.html", "Contact us", "ghost", False)],
                     m_flow([("m-hand", "Breeze partners"), ("m-heart", "Breeze Connect"), ("m-box", "Leader")]), [("about.html", "About")], "blue")
    values = section(features([("f-shield", "Channel-only commitment", "We are dedicated to our partners and never sell direct to end users."),
                               ("f-headset", "Local support", "Australian-based technical experts who know the services you sell."),
                               ("f-calendar-check", "No lock-in contracts", "Breeze services come with no lock-in contracts, for freedom and flexibility."),
                               ("f-flag", "100% Australian owned", "Head office in Adelaide, with branches across Australia.")], 4),
                     "", "values", ("Who we are", "A telco built for the channel", ""))
    total = section(features([("f-handset", "Phone systems", "Hosted 3CX, Hosted PBX, SIP trunks and Microsoft Teams calling."),
                              ("f-meeting", "Hardware", "IP phones, Microsoft Teams Rooms, headsets and unified communications hardware through Leader."),
                              ("f-router", "Connections", "Business nbn<sup>®</sup>, OptiComm, Enterprise Ethernet and 4G and 5G data."),
                              ("f-gear", "Pro services", "Pre-sales scoping, provisioning and staging, installation, deployment and after-sales support.")], 4) +
                     f'<p class="center-actions">{btn("index.html#stack", "Explore the service stack", "ghost", True)}</p>',
                     "alt", "", ("Total telco solutions", "Everything partners need to deliver complete telco solutions", ""))
    leader = section(f'''<div class="split"><div><p>Breeze Connect is powered by Leader. Partners can work with the same Australian group across voice, connectivity, hardware, training and demonstrations.</p>
<ul class="ticks"><li>{ui("check")}<span>Leader Experience Centres for remote and in-person product demonstrations</span></li><li>{ui("check")}<span>Training through the Leader partner enablement program and Leader Academy</span></li><li>{ui("check")}<span>Hardware, staging and local warranty support</span></li></ul>
<a class="btn btn-ghost" href="https://leadersystems.com.au/">Visit Leader</a></div><div>{mock(m_boxes(), "teal", "Mock-up: staged hardware ready to ship")}</div></div>''',
                     "", "leader", ("Powered by Leader", "One Australian group behind every project", ""))
    return page("about", "About Breeze Connect | Channel-only Australian telco", "Breeze Connect is a 100% Australian-owned, channel-only telco powered by Leader, supporting IT resellers and MSPs across Australia.",
                hero + values + total + leader + cta_band(), "about")
