from kit import *

GST = "Prices inc. GST unless stated."
MIN1 = "One-month minimum term. Cancel at any time by emailing help@breezeconnect.com.au."


def svc_page(slug, title, desc, hero, body_sections, rel):
    secs = "".join(body_sections)
    body = hero + section_tabs(secs) + secs + related(rel) + cta_band()
    return page(slug, title + " | Breeze Connect", desc, body)


# ---------------------------------------------------------------- Business nbn
def business_nbn():
    hero = page_hero("Connectivity", "Business nbn<sup>®</sup> and enterprise fibre",
                     "Compare business nbn<sup>®</sup> speeds, OptiComm fibre and Enterprise Ethernet. Choose the access type and performance your customer’s site needs.",
                     [btn("#plans", "View nbn® plans"), btn("#enterprise", "Enterprise fibre", "ghost", False)],
                     m_router("Business nbn®", "4G / 5G backup"), [("business-nbn.html", "Business nbn® and fibre")], "navy")
    s1 = section(steps_strip([("Service address", "Check the access available at the site"),
                              ("Access service", "Compare business nbn® or enterprise fibre"),
                              ("Site equipment", "Scope the router and backup connection")]) +
                 features([("f-fibre", "Symmetrical options", "Premium nbn<sup>®</sup> and Enterprise Ethernet plans offer matching upload and download speeds for cloud and video."),
                           ("f-globe", "Unlimited data", "Every business nbn<sup>®</sup> and Enterprise Ethernet plan in the Critical Information Summaries includes unlimited data."),
                           ("f-calendar-check", "No lock-in on nbn<sup>®</sup>", "Business nbn<sup>®</sup> services are month to month. Enterprise Ethernet has a 36-month term."),
                           ("f-gear", "Class of Service options", "Choose high or low Class of Service on Enterprise Ethernet to match performance to the budget."),
                           ("f-pin", "Static IP available", "Add a static WAN IP for $4.95 per month inc. GST, required for on-site server hosting."),
                           ("f-headset", "Australian-based support", "When something needs attention, our local technical team is here to help.")]),
                 "", "", ("Why Breeze connectivity", "Business-grade internet for every kind of site", ""))

    pro = table(["Plan", "Speed tier (Mbps)", "Typical business speed 9 am to 5 pm", "Suits", "Per month"],
                [["Breeze Pro 50", "50/20", "47 / 16 Mbps", "3 to 4 people online", "$95"],
                 ["Breeze Pro 100", "100/40", "95 / 31 Mbps", "5+ people", "$115"],
                 ["Breeze Pro 250", "250/100", "247 / 88 Mbps", "6 to 9 people", "$125"],
                 ["Breeze Pro 500", "500/200", "493 / 179 Mbps", "10+ people", "$145"],
                 ["Breeze Pro 1000", "1000/400", "865 / 328 Mbps", "20+ people", "$169"],
                 ["Breeze Pro 2000", "2000/500", "1700 / 170 Mbps", "30+ people", "$249"]],
                "nbn<sup>®</sup> Pro plans", cis("breeze-pro-nbn-cis-072024.pdf", "Pro nbn® CIS"))
    smb = table(["Plan", "Speed tier (Mbps)", "Suits", "Per month"],
                [["Breeze Lite", "25/10", "1 to 3 people online", "$79"],
                 ["Breeze Fast", "500/50", "1 to 4 people", "$99"],
                 ["Breeze Superfast", "750/50", "5 to 9 people", "$119"],
                 ["Breeze Ultrafast", "1000/100", "10+ people", "$129"],
                 ["Breeze Hyperfast", "2000/200", "10+ people", "$199"]],
                "Lite and SMB nbn<sup>®</sup> plans",
                "Speed tiers are maximum theoretical speeds in off-peak periods. " + cis("breeze-smb-nbn-cis-072024.pdf", "SMB nbn® CIS") + " " + cis("breeze-lite-nbn-cis-072024.pdf", "Lite nbn® CIS"))
    prem = table(["Plan", "Speed tier (Mbps)", "Typical business speed 9 am to 5 pm", "Suits", "Per month"],
                 [["Breeze Premium 100", "100/100", "100 / 85 Mbps", "20 to 50 people", "$155"],
                  ["Breeze Premium 200", "200/200", "200 / 170 Mbps", "20 to 50 people", "$195"],
                  ["Breeze Premium 400", "400/400", "400 / 340 Mbps", "20 to 50 people", "$245"],
                  ["Breeze Premium 500", "500/500", "500 / 500 Mbps", "20 to 50 people", "$279"]],
                 "nbn<sup>®</sup> Premium plans (FTTP, symmetrical)", cis("breeze-premium-nbn-cis-072024.pdf", "Premium nbn® CIS"))
    fw = table(["Plan", "Speed tier (Mbps)", "Typical business speed 9 am to 5 pm", "Suits", "Per month"],
               [["Breeze Wireless 100", "100/20", "Up to 100 / 20 Mbps", "1 to 4 people", "$99"],
                ["Breeze Wireless 250", "250/20", "Up to 250 / 20 Mbps", "5 to 9 people", "$109"],
                ["Breeze Wireless 400", "400/40", "Up to 400 / 40 Mbps", "10+ people", "$149"]],
               "Fixed Wireless nbn<sup>®</sup> plans", cis("breeze-fw-nbn-cis.pdf", "Fixed Wireless nbn® CIS"))
    nbn_incl = ["Unlimited data", "No lock-in contract", "Australian-based support", "Static IP available for $4.95 a month"]
    smb_cis = cis("breeze-smb-nbn-cis-072024.pdf", "Critical Information Summary")
    cards = plan_cards([
        dict(tag="Breeze Lite", name="Lite", spec="25/10 Mbps", price="$79", unit="/month", suits="1 to 3 people online", incl=nbn_incl, cis=cis("breeze-lite-nbn-cis-072024.pdf", "Critical Information Summary")),
        dict(tag="Breeze SMB", name="Fast", spec="500/50 Mbps", price="$99", unit="/month", suits="1 to 4 people", incl=nbn_incl, cis=smb_cis),
        dict(tag="Breeze SMB", name="Superfast", spec="750/50 Mbps", price="$119", unit="/month", suits="5 to 9 people", incl=nbn_incl, cis=smb_cis),
        dict(tag="Breeze SMB", name="Ultrafast", spec="1000/100 Mbps", price="$129", unit="/month", suits="10+ people", incl=nbn_incl, cis=smb_cis),
        dict(tag="Breeze SMB", name="Hyperfast", spec="2000/200 Mbps", price="$199", unit="/month", suits="10+ people", incl=nbn_incl, cis=smb_cis)], None,
        '<p class="fine-print center">Speed tiers are maximum theoretical speeds in off-peak periods. Prices inc. GST.</p>')
    plans = section(cards + f'<h3 class="sub-head">More nbn<sup>®</sup> plans</h3><div class="plan-stack">{pro}{prem}{fw}</div><p class="fine-print">{GST} Static IP $4.95 per month inc. GST.</p>',
                    "plans-section", "plans", ("Plans", "Business nbn<sup>®</sup> plans", "From small teams to large offices. All plans include unlimited data."))

    opti = section(table(["Plan", "Speed (Mbps)", "Typical business speed", "Per month", "Setup"],
                         [["Opti Lite", "25/10", "21 / 8 Mbps", "$65", "$109"],
                          ["Opti Pro 50", "50/20", "48 / 16 Mbps", "$85", "$109"],
                          ["Opti Pro 100", "100/40", "97 / 33 Mbps", "$105", "$109"],
                          ["Opti Pro 250", "250/100", "240 / 84 Mbps", "$135", "$109"],
                          ["Opti Pro 500", "500/200", "491 / 168 Mbps", "$175", "$109"],
                          ["Opti Pro 1000", "1000/400", "600 / 336 Mbps", "$205", "$109"],
                          ["Opti Fast", "100/20", "95 / 16 Mbps", "$95", "$109"],
                          ["Opti Superfast", "250/25", "230 / 21 Mbps", "$115", "$109"],
                          ["Opti Ultrafast", "1000/50", "811 / 42 Mbps", "$125", "$109"]],
                         "", cis("opticomm-lite-cis-092024.pdf", "Opti Lite CIS") + " " + cis("opticomm-pro-cis-092024.pdf", "Opti Pro CIS") + " " + cis("opticomm-smb-cis-092024.pdf", "Opti SMB CIS")),
                   "alt", "opticomm", ("OptiComm", "OptiComm fibre plans", "For sites in OptiComm estates and buildings, Breeze delivers fibre broadband over OptiComm equipment. " + GST))

    ee = section(f'''<div class="split">
<div><p>NBN Enterprise Ethernet is a Layer 2 fibre service from the Fibre Access Node direct to the site, with symmetrical bandwidth and traffic prioritisation. Pricing depends on the zone and region, so every service is quoted.</p>
{table(["Option", "What it means"], [["High Class of Service", "1:1 performance guarantee through the nbn<sup>®</sup> network"], ["Low Class of Service", "No performance guarantees; may slow at times of high network demand"]])}
<ul class="ticks"><li>{ui("check")}<span>250/250, 500/500 and 1000/1000 Mbps, other options on request</span></li>
<li>{ui("check")}<span>Unlimited data and a $0 setup fee (a fibre build contribution may apply)</span></li>
<li>{ui("check")}<span>36-month term. Prices exclude GST.</span></li></ul>
<p class="cis-row">{cis("breeze-fibre-nbn-ee-cis-low-cos-cbd-reg-1-3-012025.pdf", "Low CoS CBD, regions 1 to 3")} {cis("breeze-fibre-nbn-ee-cis-low-cos-1-3-reg-1-3-012025.pdf", "Low CoS zones 1 to 3")} {cis("ee-high-cos-cbd-reg-1.pdf", "High CoS CBD, region 1")} <a href="policies.html#connectivity">All Enterprise Ethernet CIS documents</a></p>
{btn("contact.html#enquiry", "Request an Enterprise Ethernet quote")}</div>
<div>{mock(m_flow([("m-wifi", "Fibre Access Node"), ("m-switch", "Enterprise Ethernet"), ("m-pbx", "Customer site")]), "teal", "Diagram: fibre from the Fibre Access Node to the customer site")}</div></div>''',
                 "", "enterprise", ("Enterprise fibre", "Enterprise Ethernet", ""))
    pw = section(note("nbn<sup>®</sup> and OptiComm services do not work during a power failure, and the service does not include a battery backup. VoIP phones will not work in an outage, including for calls to 000. Pair the service with a mobile backup and a battery option."), "tight")
    return svc_page("business-nbn", "Business nbn and enterprise fibre",
                    "Business nbn, Fixed Wireless, OptiComm and Enterprise Ethernet plans for Australian IT resellers and MSPs, with unlimited data and local support.",
                    hero, [s1, plans, opti, ee, pw], ["mobile-data.html", "teams-calling.html", "sip-trunks.html"])


# ---------------------------------------------------------------- Mobile data
def mobile_data():
    hero = page_hero("Connectivity", "4G and 5G data SIMs",
                     "Add mobile data for a remote site, a connected device or a backup internet connection. Data-only SIMs on part of the Telstra Wholesale Mobile Network.",
                     [btn("#plans", "View data SIM plans"), btn("business-nbn.html", "Pair with business nbn®", "ghost", False)],
                     m_router("Fixed line", "4G / 5G SIM"), [("mobile-data.html", "4G and 5G mobile data")], "navy")
    s1 = section(steps_strip([("Mobile coverage", "Check coverage at the premises"), ("Data-only SIM", "Choose the monthly allowance"), ("Cellular router", "Configure the connection and test failover")], "A mobile backup connection") +
                 features([("f-router", "Failover for nbn<sup>®</sup> and fibre", "Keep the business online when the primary connection drops. The ideal add-on to Breeze internet plans."),
                           ("f-sim", "Built for IoT", "Connect fleets of IoT devices and remote equipment with reliable data-only SIMs."),
                           ("f-calendar-check", "No lock-in contracts", "Switch or cancel any time."),
                           ("f-headset", "Australian-based support", "Support from our team of local engineers.")], 4),
                 "", "", ("Why Breeze data SIMs", "Business continuity and IoT connectivity", ""))
    plans = section(table(["Plan", "Data per month", "Per month (inc. GST)"],
                          [["Breeze 5G Data 45GB", "45 GB", "$35"], ["Breeze 5G Data 65GB", "65 GB", "$42"], ["Breeze 5G Data 100GB", "100 GB", "$49"],
                           ["Breeze 5G Data 120GB", "120 GB", "$60"], ["Breeze 5G Data 150GB", "150 GB", "$66"], ["Breeze 5G Data 180GB", "180 GB", "$72"]],
                          "", "Data only, calls and text not included. Uses part of the Telstra Wholesale Mobile Network. Download speeds are capped at 100 Mbps; typical speeds are often slower. 5G access requires a compatible 5G router and coverage."),
                    "plans-section", "plans", ("Plans", "Compare mobile data plans", ""))
    order = section(f'''<div class="steps-cards">
<article>{feat("f-truck")}<h3>1. Order SIM cards</h3><p>Order SIM cards through the Leader Dealershop. You need to be a registered Leader reseller.</p><a href="https://leadersystems.com.au/become-a-reseller/">Become a Leader reseller</a></article>
<article>{feat("f-mail")}<h3>2. Activate the SIM</h3><p>Email <a href="mailto:support@breezeconnect.com.au">support@breezeconnect.com.au</a> with the SIM card number, the customer name and the plan you want.</p></article>
<article>{feat("f-handshake")}<h3>Not a partner yet?</h3><p>Breeze does not sell direct. Become a partner to offer data SIMs to your customers.</p><a href="become-a-partner.html">Become a partner</a></article></div>''',
                    "alt", "activate", ("Getting connected", "Activate your 4G or 5G data SIM", ""))
    return svc_page("mobile-data", "4G and 5G data SIM plans",
                    "4G and 5G data-only SIM plans for business backup, remote sites and IoT, sold through Australian IT partners.",
                    hero, [s1, plans, order], ["business-nbn.html", "hosted-pbx.html", "teams-calling.html"])


# ---------------------------------------------------------------- BreezeCX
def bcx():
    hero = page_hero("Voice", "BreezeCX hosted 3CX",
                     "A fully hosted 3CX phone system for your customers. Choose a user pack and calling plan, then decide who handles deployment.",
                     [btn("#plans", "View BreezeCX plans"), btn("3cx-phone-system.html", "About 3CX licensing", "ghost", False)],
                     m_softphone(), [("3cx-hosted.html", "BreezeCX hosted 3CX")], "blue")
    s1 = section(steps_strip([("People and numbers", "Count users and existing numbers"), ("Hosted 3CX", "Choose a BreezeCX user pack"), ("Calling devices", "Connect the 3CX app or SIP phones")], "Inside a BreezeCX rollout") +
                 features([("f-wrench", "3CX certified engineers", "Our specialist 3CX certified team can help with your customer’s requirements."),
                           ("f-truck", "Deployed by Breeze option", "Have Breeze deploy the customer for you so you can focus on selling."),
                           ("f-chart", "Flexible pricing", "Choose unlimited or pay-as-you-go plans to suit each customer."),
                           ("f-calendar-check", "No lock-in contracts", "All services are month to month."),
                           ("f-headset", "Australian-based support", "Local technical support from our Australian team."),
                           ("f-doc", "3CX licensing", "Order, renew and upgrade 3CX licences through Breeze.")]),
                 "", "", ("Why BreezeCX", "Enterprise calling features without the hardware", ""))
    plans = section(table(["Plan", "Users", "Concurrent calls", "Unlimited (per month)", "PAYG (per month)"],
                          [["Lite", "2-user pack", "2", "$99", "$29"], ["Plus", "5-user pack", "5", "$195", "$55"],
                           ["Pro", "10-user pack", "10", "$370", "$90"], ["Prime", "15-user pack", "15", "$525", "$105"]],
                          "", f'Direct in-dials 50c each per month. Plans include calls to 1800 numbers and other Breeze Connect numbers. A broadband connection, phones and other hardware are not included. {MIN1} {cis("breeze-3cx-hosted-ultd.pdf", "Unlimited CIS")} {cis("breeze-3cx-hosted-payg.pdf", "PAYG CIS")}'),
                    "plans-section", "plans", ("Plans", "BreezeCX Unlimited and PAYG", GST))
    deploy = section(f'''<div class="two-cards"><article class="choice">{feat("f-people")}<h3>Partner-led deployment</h3><p>For partners with in-house technical expertise. You keep full control of deploying and managing your clients’ 3CX instances, with Breeze resources and support behind you.</p></article>
<article class="choice">{feat("f-truck")}<h3>Deployed by Breeze Connect</h3><p>Prefer to focus on sales and customer relationships? Our experienced 3CX team can deploy your customer’s system for you at a low cost. Ask us for the current price.</p></article></div>''',
                     "alt", "deploy", ("Deployment", "Choose who deploys each customer", ""))
    return svc_page("3cx-hosted", "BreezeCX hosted 3CX",
                    "BreezeCX is a hosted 3CX phone system for Australian businesses, sold through IT partners with unlimited and PAYG user packs.",
                    hero, [s1, plans, deploy], ["sip-trunks.html", "pro-services.html", "3cx-phone-system.html"])


# ---------------------------------------------------------------- Hosted PBX
def hosted_pbx():
    hero = page_hero("Voice", "Hosted PBX",
                     "A cloud phone system priced per seat, hosted in a fully redundant environment in a Sydney data centre. Ideal for businesses up to 50 seats.",
                     [btn("#plans", "View Hosted PBX plans"), btn("contact.html#enquiry", "Talk to presales", "ghost", False)],
                     m_softphone(), [("hosted-pbx.html", "Hosted PBX")], "blue")
    s1 = section(features([("f-cloud", "Hosted in Australia", "The service runs in a fully redundant environment in a data centre in Sydney."),
                           ("f-handset", "Bring SIP devices", "Connect SIP-compatible phones and softphones to make and receive calls."),
                           ("f-chart", "Lower phone system costs", "Designed to reduce what a business pays for a phone system, with the features it needs."),
                           ("f-calendar-check", "Month to month", "One-month minimum term with no lock-in.")], 4),
                 "", "", ("Why Hosted PBX", "A simple per-seat phone system", ""))
    plans = section(table(["Plan", "Per seat per month", "Calls"],
                          [["Hosted PBX PAYG", "$5.50", "Local and national 9c per call; Australian mobiles 14c per minute plus 14c connection"],
                           ["Hosted Unlimited", "$33.00", "Included calls as listed in the CIS"]], "",
                          f'Plans include calls to 1800 numbers and other Breeze Connect numbers, and a set number of fixed DIDs. More than 50 seats? Contact the Breeze team. {MIN1} {cis("breezeconnecthostedpbxpayg-cis.pdf", "PAYG CIS")} {cis("breezeconnecthostedpbxunlimited-cis.pdf", "Unlimited CIS")}') +
                    table(["Optional feature", "Price"], [["IVR (auto attendant)", "$2.95 per IVR"], ["Call queue", "$4.95 per queue"], ["Call recording", "$2.95 per handset"]], "Feature add-ons (PAYG CIS)"),
                    "plans-section", "plans", ("Plans", "Hosted PBX plans", GST))
    return svc_page("hosted-pbx", "Hosted PBX", "Breeze Connect Hosted PBX: a per-seat cloud phone system hosted in Sydney, for Australian businesses up to 50 seats.",
                    hero, [s1, plans], ["3cx-hosted.html", "inbound-numbers.html", "pro-services.html"])


# ---------------------------------------------------------------- SIP trunks
def sip_selector():
    """Interactive line selector. Every figure is from the SIP trunking CIS documents (PAYG, Unlimited and PLUS)."""
    import json
    data = {
        "payg": {"1": 7, "2": 12, "4": 21, "8": 23, "16": 38, "32": 65, "64": 110},
        "unl": {"1": 58, "2": 116, "3": 174, "4": 227, "8": 446, "16": 876},
        "plus": {"1": 59, "2": 118, "3": 177, "4": 232, "8": 456, "16": 896, "32": 1760},
        "dids": {"1": 1, "2": 2, "3": 3, "4": 5, "8": 10, "16": 20, "32": 50},
        "mins": {"1": 1000, "2": 2000, "3": 3000, "4": 4000, "8": 8000, "16": 16000, "32": 32000},
    }
    lines = [1, 2, 3, 4, 8, 16, 32, 64]
    btns = "".join(f'<button type="button" class="line-btn" data-lines="{n}" aria-pressed="{"true" if n == 4 else "false"}">{n}</button>' for n in lines)
    def card(key, name, price, note_txt, cis_html, extra=""):
        return (f'<article class="sel-card sel-card--{key}" data-plan="{key}"><h4>{name}</h4>'
                f'<p class="sel-price"><b data-price>{price}</b><span data-unit>/month</span></p>'
                f'<p class="sel-note" data-note>{note_txt}</p>{extra}<p class="sel-cis">{cis_html}</p></article>')
    cards = (card("payg", "PAYG", "$21", "Calls charged as you make them: local and national 9c per call, Australian mobiles 14c per minute plus 14c connection fee.", cis("breezeconnectsiptrunkingpayg-cis.pdf", "PAYG CIS"))
             + card("unl", "Unlimited", "$227", "Unlimited local, national, 13/1300 and Australian mobile calls, subject to the fair use policy.", cis("breezeconnectsiptrunkingunlimited-cis.pdf", "Unlimited CIS"))
             + card("plus", "PLUS", "$232", "Local and national calls included, plus a monthly allowance of Australian mobile minutes and fixed DIDs.", cis("breezeconnectsiptrunkingplus-cis.pdf", "PLUS CIS")))
    return f'''<div class="line-selector" data-sip='{json.dumps(data)}'>
<div class="ls-pick"><h3>Choose number of lines</h3><p class="ls-help">One line is one concurrent call.</p>
<div class="line-btns" role="group" aria-label="Number of lines">{btns}</div>
<p class="ls-help">Need more than 64 lines? <a href="contact.html#enquiry">Talk to presales</a>.</p></div>
<div class="ls-result" aria-live="polite"><h3>Your plan pricing <span class="ls-for">(for <span data-lines-label>4</span> lines)</span></h3>
<div class="sel-cards">{cards}</div>
<div class="plus-strip" data-plus-strip><b>PLUS</b><span>{ui("phone")}<span><b data-dids>5</b> fixed DIDs</span></span><span>{ui("m-sim", "icon")}<span><b data-mins>4,000</b> mobile minutes</span></span></div>
<p class="fine-print">Prices inc. GST per month, excluding call charges where stated. From the Breeze Connect SIP trunking Critical Information Summaries.</p>
<a class="btn btn-primary" href="contact.html#enquiry">Quote this SIP trunk{ui("arrow")}</a></div></div>'''


def sip():
    hero = page_hero("Voice", "SIP trunk plans",
                     "Connect a compatible business phone system to Breeze. Choose the number of concurrent calls, then compare PAYG, Unlimited and PLUS plans.",
                     [btn("#plans", "View SIP plans"), btn("#nfr", "NFR plans for partners", "ghost", False)],
                     m_flow([("m-3cx", "Customer phones"), ("m-pbx", "Customer PBX"), ("m-trunk", "Breeze SIP trunk")]), [("sip-trunks.html", "SIP trunks")], "blue")
    s1 = section(steps_strip([("Customer phones", "Desk phones or softphones"), ("Customer PBX", "Routes calls to the trunk"), ("Breeze SIP trunk", "External business calling")]) +
                 features([("f-cloud", "Australian infrastructure", "Voice services run on Australian infrastructure for performance and reliability."),
                           ("f-calendar-check", "No lock-in contracts", "All plans are month to month."),
                           ("f-globe", "Cloud optimised", "Relocate the office any time. The trunk only needs an internet connection."),
                           ("f-headset", "Australian-based support", "When you need help, our local team is here.")], 4),
                 "", "", ("Why Breeze SIP", "Reliable trunks for any SIP-compatible phone system", ""))
    payg = table(["Lines", "1", "2", "4", "8", "16", "32", "64"], [["PAYG per month", "$7", "$12", "$21", "$23", "$38", "$65", "$110"]],
                 "PAYG plans", "Local and national 9c per call; Australian mobiles 14c per minute plus 14c flagfall. " + cis("breezeconnectsiptrunkingpayg-cis.pdf", "PAYG CIS"))
    unl = table(["Lines", "1", "2", "3", "4", "8", "16"], [["Unlimited per month", "$58", "$116", "$174", "$227", "$446", "$876"]],
                "Unlimited plans", "Unlimited local, national and Australian mobile calls, subject to the usage policy below. " + cis("breezeconnectsiptrunkingunlimited-cis.pdf", "Unlimited CIS"))
    plus = table(["Lines", "1", "2", "3", "4", "8", "16", "32"],
                 [["Per month", "$59", "$118", "$177", "$232", "$456", "$896", "$1,760"],
                  ["Included fixed DIDs", "1", "2", "3", "5", "10", "20", "50"],
                  ["Included mobile minutes", "1,000", "2,000", "3,000", "4,000", "8,000", "16,000", "32,000"]],
                 "PLUS plans", cis("breezeconnectsiptrunkingplus-cis.pdf", "PLUS CIS"), "wide")
    packs = table(["Mobile pack", "5,000", "10,000", "15,000", "25,000", "50,000", "100,000"],
                  [["Per month", "$250", "$500", "$750", "$1,250", "$2,000", "$3,500"]],
                  "Mobile packs for PLUS plans", "Extra minutes for calls to Australian mobiles, added to an eligible PLUS plan. " + cis("breezeconnectmobilepacksforplus-cis.pdf", "Mobile Packs CIS"), "wide")
    plans = section(sip_selector() + f'<details class="all-prices"><summary>See every SIP price in a table</summary><div class="plan-stack">{payg}{unl}{plus}</div></details>'
                    + f'<h3 class="sub-head">Add more mobile minutes to PLUS</h3>{packs}', "plans-section", "plans",
                    ("Plans", "SIP trunking plans", GST + " Plans include calls to 1800 numbers and other Breeze Connect numbers. " + MIN1))
    policy = section(f'''<div class="split"><div><h3>Unlimited plans usage policy</h3><p>Unlimited plans are not permitted for:</p>
<ul class="ticks plain"><li>Telemarketing and cold calling</li><li>Continuous call forwarding or conferencing</li><li>Re-supplying or reselling any service on the network</li><li>Auto-dialling or robocalls</li><li>Call centres or telephone-based marketing businesses</li><li>Telehealth</li></ul></div>
<div><h3>Before you sell</h3>{note("SIP trunking runs over an existing internet connection and does not come with voice-quality guarantees. Customers must agree to waive the Customer Service Guarantee. The service may not suit customers who need an uninterrupted phone service with access to 000.", "info")}</div></div>''',
                     "alt", "policy", ("Good to know", "Usage policy and service conditions", ""))
    nfr = section(table(["NFR plan", "Concurrent calls", "Per month"], [["SIP NFR 2 lines", "2", "$0"], ["SIP NFR 4 lines", "4", "$9"]], "",
                        "Not-for-resale plans for partners, excluding call charges. " + cis("breezeconnectsiptrunkingnfr-cis.pdf", "SIP NFR CIS")),
                  "", "nfr", ("For partners", "SIP trunking NFR plans", "Run Breeze SIP in your own office before you sell it."))
    return svc_page("sip-trunks", "SIP trunk plans", "Breeze Connect SIP trunking for Australian IT partners: PAYG, Unlimited, PLUS and NFR plans for any SIP-compatible phone system.",
                    hero, [s1, plans, policy, nfr], ["inbound-numbers.html", "3cx-hosted.html", "3cx-phone-system.html"])


# ---------------------------------------------------------------- Teams calling
def teams():
    hero = page_hero("Microsoft Teams", "Microsoft Teams Calling",
                     "Bring Australian business numbers into Microsoft Teams. Compare per-user Operator Connect with per-channel Direct Routing.",
                     [btn("#plans", "Compare Teams plans"), btn("#compare", "Operator Connect or Direct Routing?", "ghost", False)],
                     m_teams_call("Customer enquiry", "Business number", "Sales team"), [("teams-calling.html", "Microsoft Teams Calling")], "teal")
    s1 = section(steps_strip([("Teams tenancy", "Review users and Teams Phone licensing"), ("Breeze calling", "Choose Operator Connect or Direct Routing"), ("Teams users", "Assign numbers and test calling")], "From tenant to first call") +
                 features([("f-people", "One place to work", "Chat, meetings and calls in the Teams app your customers already use."),
                           ("f-handset", "Any device", "Calls on the Teams desktop and mobile apps, in a browser or on certified desk phones."),
                           ("f-chart", "Scales with the business", "Add users or channels as the customer grows."),
                           ("f-calendar-check", "No contract terms", "Month-to-month plans."),
                           ("f-headset", "Australian-based support", "Local engineers who know Teams calling."),
                           ("f-shield", "Built on Microsoft 365", "Calling runs inside the customer’s Microsoft 365 tenant.")]),
                 "", "", ("Why Breeze for Teams", "Professional calling inside Microsoft Teams", ""))
    t_incl = ["Calls to 1800 numbers", "One-month minimum term", "Australian-based support"]
    plans = section(plan_cards([
        dict(tag="Operator Connect", name="Teams User PAYG", spec="Priced per user", price="$3.95", unit="/user/month", suits="Pay for calls as you make them", incl=t_incl, cis=cis("breezeconnectteamsocpayg-cis.pdf", "Critical Information Summary")),
        dict(tag="Operator Connect", name="Teams User Unlimited", spec="Priced per user", price="$21.95", unit="/user/month", suits="Unlimited calling plan. See the CIS for inclusions.", incl=t_incl, cis=cis("breezeconnectteamsocunlimited-cis.pdf", "Critical Information Summary"), badge="Unlimited calls"),
        dict(tag="Direct Routing", name="Teams Channel PAYG", spec="Priced per channel", price="$8.95", unit="/channel/month", suits="Larger businesses, 10+ users", incl=t_incl, cis=cis("breezeconnectteamsdirectroutingpayg-cis.pdf", "Critical Information Summary")),
        dict(tag="Direct Routing", name="Teams Channel Unlimited", spec="Priced per channel", price="$54.95", unit="/channel/month", suits="Unlimited calling plan. See the CIS for inclusions.", incl=t_incl, cis=cis("breezeconnectteamsdirectroutingunlimited-cis.pdf", "Critical Information Summary"))], 1,
        f'<p class="fine-print center">Prices inc. GST, excluding call charges on PAYG plans. {MIN1}</p>') +
                    note("Breeze Teams calling must be used with a valid Microsoft 365 subscription that includes Teams Phone. It cannot be used on its own to make or receive calls. Internet, Microsoft licences and hardware are not included.", "info"),
                    "plans-section", "plans", ("Plans", "Compare Teams Calling plans", GST))
    compare = section(f'''<div class="two-cards"><article class="choice" id="operator-connect">{feat("f-people")}<h3>Operator Connect</h3><p class="choice-tag">Breeze Teams User, priced per user</p><p>A streamlined, user-based option managed in the Microsoft Teams admin centre, with a dedicated number for each user. Ideal for small and medium businesses.</p></article>
<article class="choice" id="direct-routing">{feat("f-switch")}<h3>Direct Routing</h3><p class="choice-tag">Breeze Teams Channel, priced per channel</p><p>A channel-based model for larger businesses (10+ users) that want flexibility in adding communication channels. It becomes more cost-effective as the organisation grows.</p></article></div>
<p class="fine-print">Partners can trial Direct Routing with the Teams Direct Routing NFR plan at $0 per month. {cis("breezeconnectteamsdirectroutingnfr-cis.pdf", "DR NFR CIS")}</p>''',
                      "alt", "compare", ("Choose a model", "Operator Connect and Direct Routing", ""))
    copilot = section(features([("f-doc", "AI summaries and insights", "Microsoft offers AI-generated notes, recaps and call insights with Copilot in Teams."),
                                ("f-headset", "Speech enhancements", "Voice isolation helps callers be heard clearly from anywhere."),
                                ("f-people", "Collaborative calling", "Call handling, transfers, forwarding, simultaneous ring and busy-on-busy settings.")]) +
                      '<p class="fine-print">Copilot and calling features are provided by Microsoft and may need additional Microsoft licences.</p>',
                      "", "copilot", ("Microsoft features", "Intelligent calling with Copilot in Teams", ""))
    return svc_page("teams-calling", "Microsoft Teams Calling", "Microsoft Teams Calling from Breeze Connect: Operator Connect from $3.95 per user and Direct Routing per channel, sold through Australian IT partners.",
                    hero, [s1, plans, compare, copilot], ["teams-rooms.html", "inbound-numbers.html", "business-nbn.html"])


# ---------------------------------------------------------------- Teams Rooms
def teams_rooms():
    hero = page_hero("Microsoft Teams", "Microsoft Teams Rooms",
                     "Match the room size, camera coverage and audio pickup to the way your customer meets. Explore configurations and deployment support.",
                     [btn("contact.html#enquiry", "Discuss a meeting room project"), btn("#rooms", "Room sizes", "ghost", False)],
                     m_room(), [("teams-rooms.html", "Microsoft Teams Rooms")], "teal")
    s1 = section(steps_strip([("Room size", "Measure the room and seating layout"), ("Room system", "Match the display, camera and microphones"), ("Deployment", "Configure the room account and test a meeting")], "Design a Teams meeting room"), "tight")
    rooms = section(f'''<div class="feature-grid cols-3">
<article class="feature">{feat("f-meeting")}<h3>Small meeting rooms</h3><p>For 2 to 6 person huddle spaces: all-in-one video bars, one-cable setup and touch-free controls.</p></article>
<article class="feature">{feat("f-meeting")}<h3>Medium conference rooms</h3><p>For 6 to 12 people: higher-resolution cameras, touch panels and multi-microphone coverage.</p></article>
<article class="feature">{feat("f-meeting")}<h3>Large boardrooms</h3><p>For larger spaces: multi-camera layouts, extended audio pickup and presentation options.</p></article></div>''',
                    "", "rooms", ("Room sizes", "Meeting room solutions for every size", ""))
    life = section(features([("f-people", "Pre-sales assistance", "Product presentations, demos, expert advice and loan gear for proof of concept."),
                             ("f-doc", "Design and specification", "Room and solution design consultation for the customer’s spaces."),
                             ("f-gear", "Pre-staging and configuration", "Devices configured and tested before they arrive on site."),
                             ("f-pin", "Leader Experience Centres", "See live, running products in person or remotely before your customer decides.")], 4),
                   "alt", "", ("End-to-end services", "From concept to deployment and beyond", "Hardware is sourced through Leader."))
    return svc_page("teams-rooms", "Microsoft Teams Rooms", "Microsoft Teams Rooms design, hardware and deployment support for Australian IT partners, from huddle spaces to boardrooms.",
                    hero, [s1, rooms, life], ["teams-calling.html", "pro-services.html", "business-nbn.html"])


# ---------------------------------------------------------------- Inbound numbers
def inbound():
    hero = page_hero("Numbers and messaging", "1300 and 1800 numbers and number hosting",
                     "Give customers a national contact number and route incoming calls to the right answer point. Host fixed and mobile numbers on Breeze too.",
                     [btn("#rates", "View number hosting rates"), btn("sip-trunks.html", "View SIP plans", "ghost", False)],
                     m_inbound(), [("inbound-numbers.html", "Numbers and number hosting")], "blue")
    s1 = section(steps_strip([("Caller", "Dials the 1300 or 1800 number"), ("Inbound routing", "Routes the call to its destination"), ("Answer point", "Customer’s phone system or service")], "How an inbound call travels") +
                 features([("f-globe", "Australia-wide presence", "One national number customers can reach from anywhere."),
                           ("f-number", "Memorable and professional", "Easy-to-remember numbers that strengthen the brand."),
                           ("f-chart", "Cost-effective", "1800 numbers are free to call from Australian landlines; 1300 numbers cost a local call from a landline."),
                           ("f-link", "Keep your number", "Inbound numbers are portable if the business moves office or provider."),
                           ("f-gear", "Flexible routing", "Route calls by time of day, caller location and more."),
                           ("f-calendar-check", "No lock-in contracts", "Month-to-month services.")]),
                 "", "", ("Why Breeze inbound", "A national number for every business", ""))
    explain = section(f'''<div class="two-cards"><article class="choice">{feat("f-number")}<h3>1300 numbers</h3><p class="choice-tag">Shared cost</p><p>A ten-digit national number customers can call from anywhere in Australia for the cost of a local call from a landline. The business shares the cost. Calls from mobiles are charged at the mobile carrier’s rates.</p></article>
<article class="choice">{feat("f-number")}<h3>1800 numbers</h3><p class="choice-tag">Toll free</p><p>Free for callers from any Australian landline, with the business paying for the call. Ideal for sales, support and booking lines.</p></article></div>''',
                      "alt", "", ("Explained", "What are 1300 and 1800 numbers?", ""))
    rates = section(table(["Number", "Monthly hosting", "Setup", "Cost to receive", "Minimum cost*"],
                          [["1300 number", "$10.00", "Free", "8.5c per minute", "$17.00"], ["1800 number", "$10.00", "Free", "12c per minute", "$17.00"]], "1300 and 1800 numbers",
                          "*When attached to a PAYG 1-line SIP trunk, excluding call charges. Inbound numbers are an add-on to a Breeze SIP trunk and cannot be used on their own. " + cis("breezeconnectnumberhosting13001800-cis.pdf", "1300/1800 CIS")),
                    "plans-section", "rates", ("Rates", "Inbound number hosting", GST))
    hosting = section(table(["Fixed numbers", "1", "10", "50", "100"], [["Monthly hosting", "$1.00", "$10.00", "$45.00", "$75.00"]], "Fixed (landline) number hosting",
                            cis("breezeconnectnumberhostingfixed-cis.pdf", "Fixed number hosting CIS"), "wide") +
                      table(["Mobile number (MSN)", "Setup", "Monthly hosting"], [["Australian mobile number as a DID", "$33.00 (new number or port)", "$15.00"]], "Mobile number hosting",
                            "Requires 30 days’ notice to cancel. " + cis("breezeconnectnumberhostingmobileau-cis.pdf", "Mobile number hosting CIS")),
                      "", "hosting", ("Number hosting", "Host fixed and mobile numbers on Breeze", "Host landline and Australian mobile numbers as direct in-dials on a Breeze SIP trunk. " + GST))
    port = section(f'<div class="split"><div><p>Moving numbers to Breeze? Our team guides the port from the Porting Authority Form to cutover.</p>{btn("support.html#migration", "Open the migration checklist")}</div><div>{mock(m_ticket(), "teal", "Mock-up: a number porting ticket in progress")}</div></div>',
                   "alt", "porting", ("Porting", "Keep your customer’s existing numbers", ""))
    return svc_page("inbound-numbers", "1300 and 1800 numbers and number hosting", "1300 and 1800 inbound numbers and fixed and mobile number hosting from Breeze Connect, sold through Australian IT partners.",
                    hero, [s1, explain, rates, hosting, port], ["sip-trunks.html", "hosted-pbx.html", "sms-broadcasting.html"])


# ---------------------------------------------------------------- SMS
def sms():
    hero = page_hero("Numbers and messaging", "Business SMS broadcasting",
                     "Offer business messaging for reminders, updates and service alerts, with an easy portal your customers can manage themselves.",
                     [btn("#rates", "View SMS rates"), btn("https://sms.breezeconnect.com.au/sign-in", "SMS portal login", "ghost", False)],
                     m_sms("Your business", "Your order is ready to collect from 2 pm today. Reply STOP to opt out."), [("sms-broadcasting.html", "SMS broadcasting")], "blue")
    s1 = section(steps_strip([("Business team", "Prepare the audience and message"), ("Breeze SMS gateway", "Send the broadcast"), ("Recipients", "Receive the SMS on their mobile")], "From message to handset") +
                 features([("f-chart", "Recurring income", "Partner pricing lets you set the retail price and build a steady, recurring revenue stream."),
                           ("f-people", "Sticky for customers", "A valuable service that fits into your clients’ communication plans."),
                           ("f-shield", "White label", "Breeze stays in the background so you own the customer relationship."),
                           ("f-handshake", "100% channel only", "Breeze does not sell direct and will never compete with you."),
                           ("f-link", "Simple integration", "Use the standalone portal, or integrate with 3CX at no extra cost."),
                           ("f-globe", "Broaden your portfolio", "Add a sought-after tool to your existing voice and data products.")]),
                 "", "", ("Why Breeze SMS", "A profitable service your customers will use every day", ""))
    rates = section(table(["Item", "Price (inc. GST)"], [["SMS gateway", "$10 per month"], ["Cost per SMS", "$0.055 per message"], ["Dedicated mobile number", "$15 per month"],
                                                         ["Dedicated mobile activation", "$33 once off"], ["Custom sender ID", "$0, subject to approval"]], "",
                          "Up to 160 characters per standard message (70 with Unicode or emoji); longer messages are billed in parts. You set the retail price. " + cis("breezeconnect-sms-broadcasting.pdf", "SMS broadcasting CIS")),
                    "plans-section", "rates", ("Rates", "Simple, profitable SMS pricing", ""))
    portal = section(f'''<div class="split"><div><ul class="ticks">{"".join(f"<li>{ui('check')}<span>{x}</span></li>" for x in ["Intuitive dashboard with real-time analytics", "Advanced message scheduling", "Message history and status tracking", "Contact and group management with CSV import", "Templates with personalisation fields", "API access for integrations"])}</ul></div>
<div>{mock(m_sms("Breeze Clinic"), "teal", "Mock-up: an appointment reminder on a phone")}</div></div>''',
                     "alt", "portal", ("Portal", "Manage SMS broadcasts with ease", ""))
    ind = section(features([("f-truck", "Retail and eCommerce", "Flash sales, order confirmations and promotional offers."),
                            ("f-calendar-check", "Healthcare", "Appointment reminders, patient notifications and health campaign alerts."),
                            ("f-people", "Hospitality", "Booking confirmations, staff messages and event updates.")]) +
                  note("Commercial messages must include a working opt-out, such as “Reply STOP”, under the Spam Act 2003. Sender IDs must follow ACMA rules. SMS broadcasting does not support messages to 000, and delivery times are not guaranteed.", "info"),
                  "", "industries", ("Industries", "SMS by industry", ""))
    return svc_page("sms-broadcasting", "SMS broadcasting", "Business SMS broadcasting from Breeze Connect: a white-label SMS gateway for Australian IT partners from $10 per month.",
                    hero, [s1, rates, portal, ind], ["inbound-numbers.html", "3cx-hosted.html", "teams-calling.html"])


# ---------------------------------------------------------------- Wholesale
def wholesale():
    hero = page_hero("Voice", "Wholesale VoIP",
                     "Offer voice services under your own brand. Choose a Breeze-managed softswitch or connect your own.",
                     [btn("become-a-partner.html", "Express your interest"), btn("#models", "Compare models", "ghost", False)],
                     m_flow([("m-hand", "Your brand"), ("m-switch", "Softswitch"), ("m-3cx", "Your customers")]), [("wholesale-voip.html", "Wholesale VoIP")], "navy")
    s1 = section(steps_strip([("Your business", "Plan the offer and customer support"), ("Switching model", "Managed or bring your own softswitch"), ("Voice services", "Connect your customer’s users")], "Choose a wholesale design") +
                 features([("f-globe", "Expand your offering", "Add VoIP to your portfolio and be the one-stop shop for your clients’ communications."),
                           ("f-chart", "Recurring revenue", "Build a new, recurring revenue stream reselling wholesale VoIP."),
                           ("f-flag", "Your own brand", "Offer a unified communications service under your brand."),
                           ("f-handshake", "100% channel only", "Breeze does not sell direct and will never compete with you."),
                           ("f-portal", "Self-service portal", "Get started quickly, with technical support from Breeze."),
                           ("f-switch", "Flexible models", "Fully managed or bring your own softswitch.")]),
                 "", "", ("Why Breeze wholesale", "Lower your cost and build your own VoIP business", ""))
    models = section(f'''<div class="two-cards"><article class="choice">{feat("f-cloud")}<h3>Managed by Breeze</h3><p class="choice-tag">Recommended and most popular</p><p>Breeze provides the SIP service and a self-service portal with access to our softswitch. We manage the infrastructure and provide technical support, so you can focus on customers.</p></article>
<article class="choice">{feat("f-switch")}<h3>Bring your own softswitch</h3><p class="choice-tag">More control</p><p>For partners with their own softswitch, Breeze provides the SIP connection and DIDs, giving you more control over your infrastructure.</p></article></div>''',
                     "alt", "models", ("Models", "Choose the right wholesale model", ""))
    steps = section(f'''<ol class="steps"><li><span class="step-num">1</span>{feat("f-mail")}<h3>Express your interest</h3><p>Send your details through the partner enquiry form.</p></li>
<li><span class="step-num">2</span>{feat("f-people")}<h3>Initial consultation</h3><p>We’ll discuss your business needs and how we can help.</p></li>
<li><span class="step-num">3</span>{feat("f-book" if False else "f-doc")}<h3>Onboarding and training</h3><p>Once approved, we guide you through onboarding so you can start selling.</p></li></ol>
<p class="fine-print center">Wholesale structure, prices and terms are discussed individually for each application.</p>''',
                    "", "steps", ("Getting started", "Steps to become a VoIP provider", ""))
    return svc_page("wholesale-voip", "Wholesale VoIP", "Wholesale VoIP from Breeze Connect: managed or bring-your-own softswitch models for Australian partners building their own voice brand.",
                    hero, [s1, models, steps], ["sip-trunks.html", "inbound-numbers.html", "sms-broadcasting.html"])


# ---------------------------------------------------------------- Pro services
def pro():
    hero = page_hero("Hardware and deployment", "Pre-configuration and professional services",
                     "Scope staging, provisioning and installation with Breeze. Compare 3CX pre-configuration packages by handset count.",
                     [btn("#packages", "View packages"), btn("contact.html#enquiry", "Enquire today", "ghost", False)],
                     m_boxes(), [("pro-services.html", "Pre-configuration and pro services")], "teal")
    s1 = section(steps_strip([("Scope", "Confirm users, sites and equipment"), ("Stage", "Prepare the system and provision devices"), ("Hand over", "Test the installation with the customer")], "From brief to handover") +
                 features([("f-wrench", "3CX certified engineers", "Deploy with confidence, backed by deep 3CX expertise."),
                           ("f-headset", "Australian-based support", "Locally owned and operated, with Australian-based support."),
                           ("f-link", "End-to-end with Leader", "Breeze is powered by Leader for a complete unified communications solution."),
                           ("f-pin", "Leader Experience Centres", "Remote and in-person product demonstrations."),
                           ("f-people", "Training and enablement", "Vendor-certified training and end-customer adoption."),
                           ("f-shield", "Support and warranty", "Local support and warranty handling through Leader.")]),
                 "", "", ("Why Breeze pro services", "An extension of your technical team", ""))
    incl = "".join(f"<li>{ui('check')}<span>{x}</span></li>" for x in ["Pre-sales assistance", "IP phone device provisioning", "Yealink YMCS / RPS service option", "Product installation and adoption", "Australia-wide coverage", "Drop-ship to customer option", "End-user training and support"])
    pk = "".join(f'<article class="pkg"><p class="offer-tag">{n}</p><p class="price">{p}</p><p class="price-note">{h} · inc. GST</p></article>' for n, p, h in [("Basic pre-configuration", "$799", "1 to 10 handsets"), ("Business pre-configuration", "$1,299", "11 to 30 handsets"), ("Corporate pre-configuration", "$1,999", "31 to 100 handsets")])
    packages = section(f'<div class="pkg-grid">{pk}</div><div class="pkg-incl"><h3>Every package includes</h3><ul class="ticks cols">{incl}</ul></div>{btn("contact.html#enquiry", "Request a service")}',
                       "plans-section", "packages", ("Packages", "3CX pre-configuration packages", "Time-poor or missing a certification? Our 3CX certified voice engineers help you deploy 3CX, Yealink and Fanvil phone systems."))
    life = section(features([("f-people", "Pre-sales and design", "Dedicated pre-sales team, solution design, loan and demo gear, platform integration such as Teams."),
                             ("f-gear", "Provisioning and staging", "Device provisioning, firmware updates, configuration files and user sign-in pre-staging."),
                             ("f-truck", "Installation and deployment", "On-site or remote installation and deployment support."),
                             ("f-headset", "Support and after sales", "Technical support, local warranty and returns handling.")], 4),
                   "alt", "", ("Professional services", "Support across the whole project", ""))
    return svc_page("pro-services", "Pre-configuration and professional services", "3CX pre-configuration packages and professional services from Breeze Connect for Australian IT partners.",
                    hero, [s1, packages, life], ["3cx-hosted.html", "teams-rooms.html", "3cx-phone-system.html"])


# ---------------------------------------------------------------- 3CX phone system
def three_cx():
    hero = page_hero("Hardware and deployment", "3CX phone system",
                     "Design a business phone system around 3CX, a compatible SIP service and the devices your customer needs. Order, renew and upgrade 3CX licences through Breeze.",
                     [btn("contact.html#enquiry", "Discuss a 3CX deployment"), btn("3cx-hosted.html", "Prefer fully hosted? BreezeCX", "ghost", False)],
                     m_softphone(), [("3cx-phone-system.html", "3CX phone system")], "blue")
    s1 = section(steps_strip([("3CX platform", "Select licensing and hosting"), ("SIP connection", "Connect business numbers with Breeze SIP"), ("Users and devices", "Provision phones and apps")], "Plan the three parts") +
                 features([("f-people", "Unified communications", "3CX brings calls, video, messaging and live chat into one interface."),
                           ("f-handset", "Mobility", "3CX mobile apps let staff work from anywhere."),
                           ("f-link", "CRM integration", "3CX matches caller IDs to CRM records and logs calls automatically."),
                           ("f-cloud", "On-premise or hosted", "Run 3CX on site, in the customer’s cloud, or fully hosted with BreezeCX."),
                           ("f-wrench", "Certified Breeze engineers", "Our 3CX certified team can help design and deploy the system."),
                           ("f-handshake", "Partner profitability protected", "Breeze does not sell direct, so your margins and relationships are protected.")]) +
                 '<p class="fine-print">3CX features are provided by 3CX Ltd. Check current 3CX editions and licensing for details.</p>',
                 "", "", ("Why 3CX with Breeze", "A flexible phone system platform", ""))
    return svc_page("3cx-phone-system", "3CX phone system", "3CX phone system design and licensing through Breeze Connect, with Breeze SIP trunks and 3CX certified engineers.",
                    hero, [s1], ["3cx-hosted.html", "sip-trunks.html", "pro-services.html"])
