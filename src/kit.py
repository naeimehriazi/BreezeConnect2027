"""Shared building blocks for the Breeze Connect static site.

Run `python3 src/build.py` from the breeze-connect folder to regenerate every page.
"""
import html

E = html.escape

# ---------------------------------------------------------------------------
# Icons
# UI icons use a 24px grid. Feature icons are light line illustrations on a 64px grid.
# ---------------------------------------------------------------------------
UI_ICONS = {
    "arrow": '<path d="M5 12h14m-6-6 6 6-6 6"/>',
    "down": '<path d="m6 9 6 6 6-6"/>',
    "check": '<path d="m5 12 4 4L19 6"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "close": '<path d="M6 6l12 12M18 6 6 18"/>',
    "phone": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2Z"/>',
    "alert": '<path d="M12 3 2 20h20L12 3Z"/><path d="M12 10v4m0 3v.01"/>',
    "play": '<path d="m8 5 11 7-11 7V5Z"/>',
    "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8l-6-6Zm0 0v6h6"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 6 9 7 9-7"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "external": '<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
    # Small menu icons (Leader-style mega menu)
    "m-wifi": '<path d="M2 8.5a15 15 0 0 1 20 0M5 12a10 10 0 0 1 14 0M8.5 15.5a5 5 0 0 1 7 0"/><circle cx="12" cy="19" r="1"/>',
    "m-sim": '<path d="M7 3h7l4 4v14H7V3Z"/><rect x="9.5" y="11" width="6" height="6" rx="1"/>',
    "m-cloud": '<path d="M7 18a4 4 0 0 1-.5-8A6 6 0 0 1 18 9a4.5 4.5 0 0 1-.5 9H7Z"/>',
    "m-pbx": '<rect x="4" y="4" width="16" height="6" rx="1.5"/><rect x="4" y="14" width="16" height="6" rx="1.5"/><path d="M8 7h.01M8 17h.01"/>',
    "m-trunk": '<path d="M3 12h18M7 8l-4 4 4 4M17 8l4 4-4 4"/>',
    "m-switch": '<rect x="3" y="9" width="18" height="6" rx="1.5"/><path d="M7 12h.01M11 12h.01M15 12h2M12 9V5M8 5h8"/>',
    "m-teams": '<rect x="3" y="6" width="12" height="12" rx="2"/><path d="M6.5 9.5h5M9 9.5V15"/><path d="M15 9h4a2 2 0 0 1 2 2v4a3 3 0 0 1-3 3h-3"/>',
    "m-room": '<rect x="3" y="4" width="18" height="11" rx="1.5"/><path d="M9 20h6M12 15v5"/><circle cx="12" cy="9.5" r="2"/>',
    "m-number": '<path d="M5 9h14M5 15h14M10 4 8 20M16 4l-2 16"/>',
    "m-sms": '<path d="M4 5h16v11H9l-5 4V5Z"/><path d="M8 9h8M8 12h5"/>',
    "m-gear": '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"/>',
    "m-box": '<path d="M3 7.5 12 3l9 4.5v9L12 21l-9-4.5v-9Z"/><path d="m3 7.5 9 4.5 9-4.5M12 12v9"/>',
    "m-3cx": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 7h6M9 11h6M9 15h3"/>',
    "m-heart": '<path d="M12 20s-8-4.6-8-10.2A4.3 4.3 0 0 1 12 7a4.3 4.3 0 0 1 8 2.8C20 15.4 12 20 12 20Z"/><path d="M7 12h2.5l1.5-2.5 2 5 1.5-2.5H17"/>',
    "m-hand": '<path d="m3 12 4-4 4 2 3-3 4 4-6 6-3-1-2 2-4-4Z"/><path d="M14 7l3-1 4 4"/>',
    "m-book": '<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2V5Z"/><path d="M4 19a2 2 0 0 1 2-2h13"/>',
    "m-login": '<path d="M14 4h4a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-4M10 16l4-4-4-4M14 12H4"/>',
    "m-gift": '<rect x="4" y="9" width="16" height="11" rx="1"/><path d="M3 9h18M12 9v11M12 9c-1.5-4-6-4-5-1s5 1 5 1Zm0 0c1.5-4 6-4 5-1s-5 1-5 1Z"/>',
    "m-ticket": '<path d="M4 7h16v3a2 2 0 0 0 0 4v3H4v-3a2 2 0 0 0 0-4V7Z"/><path d="M14 7v10" stroke-dasharray="2 2"/>',
    "m-status": '<path d="M3 12h4l2-5 4 10 2-5h6"/>',
    "m-remote": '<rect x="3" y="4" width="18" height="12" rx="1.5"/><path d="M8 20h8M12 16v4M9 10h6m-2-2 2 2-2 2"/>',
    "m-port": '<path d="M7 7h11l-3-3M17 17H6l3 3"/>',
    "m-doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8l-6-6Zm0 0v6h6M8 13h8m-8 4h5"/>',
    "m-info": '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.01"/>',
    "m-mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 6 9 7 9-7"/>',
}

# Light line illustrations (64 x 64). Drawn thin and pale, in the spirit of the reference icons.
FEATURE_ICONS = {
    "f-router": '<rect x="10" y="34" width="44" height="14" rx="4"/><path d="M18 34 14 14M46 34l4-20"/><path d="M18 41h.01M24 41h.01M30 41h.01"/><path d="M40 41h8"/><path d="M26 22a8 8 0 0 1 12 0M22 18a14 14 0 0 1 20 0"/>',
    "f-handset": '<rect x="10" y="22" width="44" height="26" rx="4"/><path d="M14 22c0-6 4-10 8-10h20c4 0 8 4 8 10"/><path d="M22 30h20v10H22z"/><path d="M26 34h.01M32 34h.01M38 34h.01M26 37h.01M32 37h.01M38 37h.01"/>',
    "f-headset": '<path d="M14 36v-6a18 18 0 0 1 36 0v6"/><rect x="10" y="34" width="9" height="14" rx="3"/><rect x="45" y="34" width="9" height="14" rx="3"/><path d="M50 48c0 5-4 8-10 8h-4"/><rect x="30" y="53" width="7" height="5" rx="2"/>',
    "f-sms": '<rect x="18" y="6" width="26" height="50" rx="5"/><path d="M27 51h8"/><rect x="28" y="16" width="28" height="18" rx="3"/><path d="M33 34l-3 6 8-6"/><path d="M33 22h18M33 27h12"/>',
    "f-cal": '<rect x="10" y="14" width="44" height="40" rx="4"/><path d="M10 24h44M20 8v10M44 8v10"/><path d="M18 32h28M18 40h28M18 48h16" stroke-dasharray="3 4"/>',
    "f-chart": '<path d="M10 54h46M12 54V12"/><path d="M18 44l10-10 8 6 16-18"/><path d="M44 22h8v8"/><path d="M20 50v-4M26 50v-8M32 50v-6M38 50v-10M44 50v-14M50 50v-18" stroke-dasharray="1 2"/>',
    "f-shield": '<path d="M32 8 12 16v14c0 12 9 21 20 26 11-5 20-14 20-26V16L32 8Z"/><path d="m23 32 6 6 12-13"/>',
    "f-people": '<circle cx="24" cy="22" r="8"/><path d="M10 52c0-9 6-15 14-15s14 6 14 15"/><circle cx="44" cy="20" r="6"/><path d="M42 33c7 0 12 5 12 13"/>',
    "f-doc": '<path d="M38 8H18a4 4 0 0 0-4 4v40a4 4 0 0 0 4 4h28a4 4 0 0 0 4-4V20L38 8Z"/><path d="M38 8v12h12"/><circle cx="32" cy="32" r="5"/><path d="M24 46c1-5 4-7 8-7s7 2 8 7"/><circle cx="18" cy="50" r="7"/><path d="m15 50 2.5 2.5L22 48"/>',
    "f-open": '<circle cx="32" cy="12" r="3"/><path d="M30 14 14 28M34 14l16 14"/><rect x="10" y="28" width="44" height="20" rx="3" transform="rotate(-6 32 38)"/><path d="M20 42v-6h3a3 3 0 0 1 0 6h-3Zm10-6h6M30 39h5M30 42h6M40 42v-6l6 6v-6" transform="rotate(-6 32 38)"/>',
    "f-globe": '<circle cx="32" cy="32" r="22"/><path d="M10 32h44M32 10c6 6 9 14 9 22s-3 16-9 22c-6-6-9-14-9-22s3-16 9-22Z"/>',
    "f-cloud": '<path d="M18 46a10 10 0 0 1-1-20 15 15 0 0 1 29-3 11 11 0 0 1 1 23H18Z"/><path d="M26 38h12M32 32v12" />',
    "f-number": '<rect x="8" y="16" width="48" height="32" rx="5"/><path d="M16 26h8M16 32h12M16 38h6"/><path d="M36 26h12v12H36z"/><path d="M40 30h4v4h-4z"/>',
    "f-gear": '<circle cx="32" cy="32" r="8"/><path d="M32 10v8M32 46v8M10 32h8M46 32h8M16.5 16.5l5.7 5.7M41.8 41.8l5.7 5.7M16.5 47.5l5.7-5.7M41.8 22.2l5.7-5.7"/><circle cx="32" cy="32" r="16"/>',
    "f-truck": '<path d="M6 18h32v24H6zM38 26h10l8 8v8H38"/><circle cx="16" cy="46" r="5"/><circle cx="46" cy="46" r="5"/>',
    "f-portal": '<rect x="6" y="10" width="52" height="36" rx="3"/><path d="M6 18h52M11 14h.01M15 14h.01M19 14h.01"/><path d="M24 54h16M32 46v8"/><path d="M12 24h14v16H12zM30 24h22M30 30h16M30 36h20"/>',
    "f-fibre": '<path d="M6 40c10 0 10-16 20-16s10 16 20 16 6-4 12-4"/><path d="M6 30c10 0 10-16 20-16s10 16 20 16 6-4 12-4" stroke-dasharray="2 4"/><circle cx="26" cy="24" r="2"/><circle cx="46" cy="40" r="2"/>',
    "f-sim": '<path d="M18 6h20l10 10v42H18V6Z"/><rect x="24" y="28" width="18" height="18" rx="2"/><path d="M24 37h18M33 28v18"/>',
    "f-meeting": '<rect x="10" y="8" width="44" height="26" rx="2"/><circle cx="32" cy="19" r="4"/><path d="M26 30c1-4 3-6 6-6s5 2 6 6"/><path d="M8 50h48M14 50l4-10h28l4 10"/>',
    "f-wrench": '<path d="M40 8a12 12 0 0 0-11 16L10 43a5 5 0 0 0 7 7l19-19A12 12 0 0 0 52 20l-7 5-6-2-2-6 5-7a12 12 0 0 0-2-2Z"/>',
    "f-handshake": '<path d="M6 30 16 20l10 4 8-6 10 4 14 10"/><path d="M6 30l14 14 6-2 4 4 4-2 4 4 4-2 4 4 12-12"/><path d="M26 24l8 8"/>',
    "f-flag": '<path d="M14 58V8"/><path d="M14 10h32l-6 10 6 10H14"/>',
    "f-switch": '<rect x="6" y="24" width="52" height="16" rx="3"/><path d="M12 32h.01M18 32h.01M24 32h.01M30 32h.01M38 32h14"/><path d="M20 24V14h24v10M32 14V6"/>',
    "f-pin": '<path d="M32 56S16 42 16 28a16 16 0 0 1 32 0c0 14-16 28-16 28Z"/><circle cx="32" cy="28" r="6"/>',
    "f-link": '<path d="M27 37a8 8 0 0 0 11 0l8-8a8 8 0 0 0-11-11l-3 3"/><path d="M37 27a8 8 0 0 0-11 0l-8 8a8 8 0 0 0 11 11l3-3"/>',
    "f-calendar-check": '<rect x="10" y="14" width="44" height="40" rx="4"/><path d="M10 24h44M20 8v10M44 8v10"/><path d="m24 40 6 6 12-12"/>',
    "f-power": '<path d="M24 8v12M40 8v12"/><path d="M16 20h32v10a16 16 0 0 1-32 0V20Z"/><path d="M32 46v12"/>',
    "f-mail": '<rect x="8" y="14" width="48" height="36" rx="4"/><path d="m8 18 24 18 24-18"/>',
}


def ui(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def feat(name):
    return f'<svg class="f-icon" aria-hidden="true" viewBox="0 0 64 64"><use href="#{name}"/></svg>'


def sprite():
    parts = ['<svg class="icon-defs" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">']
    for k, v in UI_ICONS.items():
        parts.append(f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>')
    for k, v in FEATURE_ICONS.items():
        parts.append(f'<symbol id="{k}" viewBox="0 0 64 64">{v}</symbol>')
    parts.append('</svg>')
    return "\n".join(parts)


# ---------------------------------------------------------------------------
# Mock-up imagery
# Illustrated device and scene mock-ups stand in for photography.
# Each returns an HTML fragment wrapped in a .mock frame with a decorative arc.
# ---------------------------------------------------------------------------

def mock(inner, tone="blue", label="", cls=""):
    aria = f' role="img" aria-label="{E(label)}"' if label else ' aria-hidden="true"'
    return f'<div class="mock mock--{tone} {cls}"{aria}><span class="mock-arc"></span>{inner}</div>'


def phone(screen, cls=""):
    return f'<div class="device-phone {cls}"><span class="phone-notch"></span><div class="phone-screen">{screen}</div></div>'


def browser(screen, title="", cls=""):
    return (f'<div class="device-browser {cls}"><div class="browser-bar"><i></i><i></i><i></i>'
            f'<span>{E(title)}</span></div><div class="browser-screen">{screen}</div></div>')


def m_sms(sender="Breeze Clinic", text="Hi Alex, this is a reminder of your appointment tomorrow at 10:00 am. Reply STOP to opt out."):
    screen = (f'<div class="sms-head"><span class="sms-back">‹</span><b>{E(sender)}</b></div>'
              f'<div class="sms-day">Today 9:00 am</div><div class="sms-bubble">{E(text)}</div>')
    return phone(screen)


def m_teams_call(caller="Bookings line", number="1300 000 000", who="Reception"):
    return (f'<div class="call-card"><div class="call-top"><span class="teams-badge">T</span><span>Microsoft Teams</span></div>'
            f'<div class="call-avatar">{E(caller[:1])}</div><b>{E(caller)}</b><small>{E(number)} · {E(who)}</small>'
            f'<div class="call-actions"><span class="ca ca-decline">{ui("phone")}</span><span class="ca ca-accept">{ui("phone")}</span></div></div>')


def m_router(primary="Business nbn®", backup="4G / 5G backup"):
    return ('<div class="router-scene"><div class="router-box"><span class="ant ant-l"></span><span class="ant ant-r"></span>'
            '<span class="led on"></span><span class="led on"></span><span class="led"></span><span class="led on"></span></div>'
            f'<div class="status-chip chip-ok"><span></span>{E(primary)}: online</div>'
            f'<div class="status-chip chip-standby"><span></span>{E(backup)}: standby</div></div>')


def m_portal(title="Partner portal"):
    rows = "".join(f'<div class="pt-row"><span>{a}</span><em class="{c}">{b}</em></div>' for a, b, c in [
        ("Breeze Clinic · nbn® Pro 100", "Active", "ok"),
        ("Breeze Clinic · Teams Operator Connect", "Active", "ok"),
        ("Breeze Clinic · SMS gateway", "Active", "ok"),
        ("New order · SIP trunk 4 lines", "In progress", "wait"),
    ])
    screen = ('<div class="portal-ui"><aside><b>Breeze</b><span class="on">Services</span><span>Orders</span>'
              '<span>Numbers</span><span>Call records</span><span>Billing</span></aside>'
              f'<div class="pt-main"><div class="pt-title">Customer services</div>{rows}'
              '<div class="pt-tiles"><div><small>Services</small><b>24</b></div><div><small>Open orders</small><b>3</b></div>'
              '<div><small>Tickets</small><b>1</b></div></div></div></div>')
    return browser(screen, title)


def portal_video():
    """The real partner portal screen recording (12 seconds, no sound) in a framed player."""
    return ('<figure class="video-frame"><div class="video-glow" aria-hidden="true"></div>'
            '<video id="portal-video" class="portal-video" src="assets/video/portal-demo.mp4" poster="assets/video/portal-demo-poster.jpg" '
            'muted loop playsinline preload="metadata" controls aria-label="Breeze partner portal demonstration, showing the customer list"></video>'
            '<figcaption>Breeze partner portal demo · 12 seconds, no sound</figcaption></figure>')


def m_flow(steps):
    """A horizontal three-node flow drawn as cards, used where a diagram suits better than a photo."""
    out = ['<div class="flow-mock">']
    for i, (icon, label) in enumerate(steps):
        if i:
            out.append('<span class="flow-line"></span>')
        out.append(f'<div class="flow-node">{ui(icon, "icon")}<span>{E(label)}</span></div>')
    out.append('</div>')
    return "".join(out)


def m_room():
    return ('<div class="room-scene"><div class="room-screen"><div class="tile"></div><div class="tile"></div>'
            '<div class="tile"></div><div class="tile"></div></div><div class="room-bar"></div>'
            '<div class="room-table"></div><div class="room-panel">Join</div></div>')


def m_boxes():
    return ('<div class="boxes-scene"><div class="box b1"><span>Handsets</span></div><div class="box b2"><span>Headsets</span></div>'
            '<div class="box b3"><span>Router</span></div><div class="tag-chip">Staged and tested</div></div>')


def m_inbound():
    return ('<div class="inbound-scene"><div class="ib-number">1300 000 000</div>'
            '<div class="ib-rules"><span>Business hours → Reception</span><span>After hours → Voicemail</span>'
            '<span>Overflow → Mobile</span></div></div>')


def m_ticket():
    return ('<div class="ticket-card"><div class="tk-head"><b>Ticket #10482</b><em>In progress</em></div>'
            '<p>Port 2 numbers to SIP trunk</p><div class="tk-steps"><span class="done">Received</span>'
            '<span class="done">Porting form checked</span><span class="now">Submitted to carrier</span><span>Cutover</span></div></div>')


def m_softphone():
    keys = "".join(f"<span>{k}</span>" for k in "123456789*0#")
    return phone(f'<div class="dialer"><div class="dial-num">08 0000 0000</div><div class="keys">{keys}</div><div class="dial-call"></div></div>')


# ---------------------------------------------------------------------------
# Page chrome
# ---------------------------------------------------------------------------
SERVICES_MENU = [
    ("business-nbn.html", "m-wifi", "Business nbn® and fibre", "nbn®, OptiComm and Enterprise Ethernet"),
    ("mobile-data.html", "m-sim", "4G and 5G mobile data", "Data SIMs for backup and IoT"),
    ("3cx-hosted.html", "m-cloud", "BreezeCX hosted 3CX", "Hosted 3CX by user pack"),
    ("hosted-pbx.html", "m-pbx", "Hosted PBX", "Cloud phone system per seat"),
    ("sip-trunks.html", "m-trunk", "SIP trunks", "PAYG, Unlimited, PLUS and NFR"),
    ("wholesale-voip.html", "m-switch", "Wholesale VoIP", "Managed or bring your own softswitch"),
    ("teams-calling.html", "m-teams", "Microsoft Teams Calling", "Operator Connect and Direct Routing"),
    ("teams-rooms.html", "m-room", "Microsoft Teams Rooms", "Meeting rooms, small to large"),
    ("inbound-numbers.html", "m-number", "Numbers and number hosting", "1300, 1800, fixed and mobile"),
    ("sms-broadcasting.html", "m-sms", "SMS broadcasting", "Reminders, alerts and campaigns"),
    ("pro-services.html", "m-gear", "Pre-configuration and pro services", "Staging, deployment and training"),
    ("3cx-phone-system.html", "m-3cx", "3CX phone system", "Licensing and system design"),
]

PARTNER_MENU = [
    ("partners.html", "m-hand", "Why partner with Breeze", "Channel only, powered by Leader"),
    ("become-a-partner.html", "m-gift", "Become a partner", "Start your partner enquiry"),
    ("partners.html#nfr", "m-teams", "NFR plans", "Use Breeze in your own office"),
    ("partners.html#start", "m-book", "Getting started and training", "Three steps to your first customer"),
    ("connected-clinic.html", "m-heart", "Use case: connected clinic", "Six services working together"),
    ("https://portal.breezeconnect.com.au/", "m-login", "Partner portal", "Orders, services and billing"),
]

SUPPORT_MENU = [
    ("support.html", "m-ticket", "Support centre", "Tickets, guides and contacts"),
    ("support.html#migration", "m-port", "Migration and number porting", "Checklist and porting forms"),
    ("https://status.breezeconnect.com.au/", "m-status", "Service status", "Live Breeze network status"),
    ("https://get.teamviewer.com/breezeconnect", "m-remote", "Remote support session", "Connect with our engineers"),
    ("policies.html", "m-doc", "Policies and CIS documents", "Critical Information Summaries"),
    ("contact.html", "m-mail", "Contact us", "Phone, email and branches"),
]


def _menu_items(items):
    out = []
    for href, icon, title, desc in items:
        ext = href.startswith("http")
        out.append(f'<a class="mm-item" href="{href}"{" rel=noopener" if ext else ""}>{ui(icon, "mm-icon")}'
                   f'<span><b>{E(title)}</b><small>{E(desc)}</small></span></a>')
    return out


def _mega(menu_id, label, items, cols, panel):
    items_html = _menu_items(items)
    per = -(-len(items_html) // cols)
    col_html = "".join(f'<div class="mm-col">{"".join(items_html[i*per:(i+1)*per])}</div>' for i in range(cols))
    return (f'<li class="nav-item has-menu"><button class="nav-trigger" aria-expanded="false" aria-controls="{menu_id}">'
            f'{label}{ui("down")}</button><div class="mega" id="{menu_id}" hidden><div class="mega-inner">'
            f'<div class="mm-cols mm-cols-{cols}">{col_html}</div>{panel}</div></div></li>')


def _panel(eyebrow, title, href, cta, art, tone="navy"):
    return (f'<a class="mm-panel mm-panel--{tone}" href="{href}"><span class="mm-eyebrow">{E(eyebrow)}</span>'
            f'<span class="mm-title">{E(title)}</span><span class="mm-art">{art}</span>'
            f'<span class="mm-cta">{E(cta)} {ui("arrow")}</span></a>')


def brand(light=False):
    src = "assets/breeze-connect-logo-light.png" if light else "assets/breeze-connect-logo.png"
    return (f'<a href="index.html" class="brand{" brand--light" if light else ""}" aria-label="Breeze Connect home">'
            f'<img src="{src}" width="191" height="34" alt="Breeze Connect">'
            '<small class="brand-tag">powered by Leader</small></a>')


def header(active=""):
    svc_panel = _panel("Use case", "How a connected clinic works", "connected-clinic.html", "See the clinic",
                       '<span class="mini-phone"><span class="mini-bubble">Reminder: appointment tomorrow at 10:00 am</span></span>'
                       '<span class="mini-call"><b>Bookings line</b><small>Microsoft Teams</small></span>')
    partner_panel = _panel("Partner portal", "Run every customer service in one place", "partners.html#portal", "See the portal",
                           '<span class="mini-browser"><i></i><i></i><i></i><span></span><span></span><span></span></span>', "teal")
    support_panel = _panel("Moving a customer?", "Plan the migration with our local team", "support.html#migration", "Open the checklist",
                           '<span class="mini-ticket"><b>Port request</b><span class="d"></span><span class="d"></span><span></span></span>', "blue")
    def cur(name):
        return ' aria-current="page"' if active == name else ""
    return f'''<div class="utility-bar"><div class="container utility-inner">
<a href="tel:1300127339" class="utility-phone">{ui("phone")}1300 127 339</a>
<nav aria-label="Account and service links"><a href="https://status.breezeconnect.com.au/">Service status</a><a href="https://paymybill.breezeconnect.com.au/">Pay my bill</a><a href="https://portal.breezeconnect.com.au/" class="utility-login">Partner login</a></nav>
</div></div>
<header class="site-header" id="top"><div class="container header-inner">
{brand()}
<nav class="main-nav" aria-label="Main"><ul class="nav-list">
{_mega("menu-services", "Services", SERVICES_MENU, 3, svc_panel)}
<li class="nav-item"><a class="nav-link" href="connected-clinic.html"{cur("usecases")}>Use cases</a></li>
{_mega("menu-partners", "Partners", PARTNER_MENU, 2, partner_panel)}
{_mega("menu-support", "Support", SUPPORT_MENU, 2, support_panel)}
<li class="nav-item"><a class="nav-link" href="about.html"{cur("about")}>About</a></li>
</ul></nav>
<div class="header-actions"><a class="btn btn-primary btn-sm" href="become-a-partner.html">Become a partner</a>
<button class="menu-toggle" aria-expanded="false" aria-controls="mobile-nav" aria-label="Open menu">{ui("menu", "icon icon-open")}{ui("close", "icon icon-close")}</button></div>
</div>
{mobile_nav()}
</header>'''


def mobile_nav():
    def group(title, items):
        links = "".join(f'<li><a href="{h}">{E(t)}</a></li>' for h, _, t, _ in items)
        return f'<details><summary>{title}</summary><ul>{links}</ul></details>'
    return ('<nav class="mobile-nav" id="mobile-nav" aria-label="Mobile" hidden>'
            + group("Services", SERVICES_MENU)
            + '<a class="mobile-link" href="connected-clinic.html">Use cases</a>'
            + group("Partners", PARTNER_MENU) + group("Support", SUPPORT_MENU)
            + '<a class="mobile-link" href="about.html">About</a>'
            + '<a class="btn btn-primary" href="become-a-partner.html">Become a partner</a></nav>')


def footer():
    svc = "".join(f'<li><a href="{h}">{E(t)}</a></li>' for h, _, t, _ in SERVICES_MENU[:10])
    return f'''<footer class="site-footer"><div class="container footer-grid">
<div class="footer-brand">{brand(light=True)}
<p>Australian channel-only telco for IT resellers, MSPs and system integrators.</p>
<address><a href="tel:1300127339">1300 127 339</a><br><a href="mailto:help@breezeconnect.com.au">help@breezeconnect.com.au</a><br>165 Franklin Street, Adelaide SA 5000<br>Monday to Friday, 9:00 am to 5:30 pm</address></div>
<nav aria-label="Services"><h2>Services</h2><ul>{svc}</ul></nav>
<nav aria-label="Partners"><h2>Partners</h2><ul><li><a href="partners.html">Why partner with Breeze</a></li><li><a href="become-a-partner.html">Become a partner</a></li><li><a href="partners.html#nfr">NFR plans</a></li><li><a href="connected-clinic.html">Use case: connected clinic</a></li><li><a href="https://portal.breezeconnect.com.au/">Partner portal</a></li><li><a href="https://leadersystems.com.au/become-a-reseller/">Become a Leader reseller</a></li></ul></nav>
<nav aria-label="Support and company"><h2>Support</h2><ul><li><a href="support.html">Support centre</a></li><li><a href="support.html#migration">Migration and porting</a></li><li><a href="https://status.breezeconnect.com.au/">Service status</a></li><li><a href="https://paymybill.breezeconnect.com.au/">Pay my bill</a></li><li><a href="policies.html">Policies and CIS documents</a></li><li><a href="about.html">About us</a></li><li><a href="contact.html">Contact us</a></li></ul></nav>
</div>
<div class="container footer-base"><p>© 2026 Breeze Connect. nbn<sup>®</sup> is a registered trademark of nbn co limited. Microsoft and Microsoft Teams are trademarks of the Microsoft group of companies. 3CX is a trademark of 3CX Ltd.</p></div>
</footer>
<a class="mobile-cta btn btn-primary" href="become-a-partner.html">Become a partner</a>'''


def page(slug, title, description, body, active=""):
    return f'''<!doctype html>
<html lang="en-AU">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#103653">
<title>{E(title)}</title>
<meta name="description" content="{E(description)}">
<link rel="icon" href="assets/favicon.png" type="image/png">
<link rel="stylesheet" href="styles.css">
<script src="app.js" defer></script>
</head>
<body data-page="{slug}">
<a class="skip-link" href="#main">Skip to content</a>
{sprite()}
{header(active)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
'''


# ---------------------------------------------------------------------------
# Section helpers
# ---------------------------------------------------------------------------

def btn(href, label, kind="primary", arrow=True):
    return f'<a class="btn btn-{kind}" href="{href}">{E(label)}{ui("arrow") if arrow else ""}</a>'


def page_hero(eyebrow, h1, lead, ctas, art, crumbs=None, tone="blue"):
    crumb = ""
    if crumbs:
        trail = "".join(f'<li><a href="{h}">{E(t)}</a></li>' for h, t in crumbs)
        crumb = f'<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li>{trail}</ol></nav>'
    return f'''<section class="page-hero"><div class="container page-hero-inner">
<div class="ph-copy">{crumb}<p class="eyebrow">{E(eyebrow)}</p><h1>{h1}</h1><p class="lead">{lead}</p><div class="hero-actions">{"".join(ctas)}</div></div>
<div class="ph-art">{mock(art, tone)}</div></div></section>'''


def section(inner, cls="", sid="", head=None):
    idattr = f' id="{sid}"' if sid else ""
    h = ""
    if head:
        eyebrow, title, intro = head
        h = (f'<div class="section-head"><span class="accent-bar"></span>{f"<p class=eyebrow>{E(eyebrow)}</p>" if eyebrow else ""}'
             f'<h2>{title}</h2>{f"<p>{intro}</p>" if intro else ""}</div>')
    return f'<section class="section {cls}"{idattr}><div class="container">{h}{inner}</div></section>'


def steps_strip(items, title="How it connects"):
    li = "".join(f'<li><span class="ss-num">{i+1}</span><b>{E(a)}</b><small>{E(b)}</small></li>' for i, (a, b) in enumerate(items))
    return f'<div class="steps-strip" aria-label="{E(title)}"><p class="ss-title">{E(title)}</p><ol>{li}</ol></div>'


def features(items, cols=3):
    cards = "".join(f'<article class="feature">{feat(ic)}<h3>{t if "<" in t else E(t)}</h3><p>{d}</p></article>' for ic, t, d in items)
    return f'<div class="feature-grid cols-{cols}">{cards}</div>'


def table(headers, rows, caption="", note="", cls=""):
    th = "".join(f'<th scope="col">{h}</th>' for h in headers)
    body = ""
    for r in rows:
        cells = "".join((f'<th scope="row">{c}</th>' if i == 0 else f'<td>{c}</td>') for i, c in enumerate(r))
        body += f"<tr>{cells}</tr>"
    cap = f"<caption>{caption}</caption>" if caption else ""
    nt = f'<p class="table-note">{note}</p>' if note else ""
    return f'<div class="table-wrap {cls}"><table>{cap}<thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>{nt}'


def cis(file, label):
    return f'<a class="cis-link" href="cis/{file}">{ui("file")}{E(label)}</a>'


def related(items):
    lookup = {h: (ic, t, d) for h, ic, t, d in SERVICES_MENU}
    cards = ""
    for h in items:
        ic, t, d = lookup[h]
        cards += f'<a class="related-card" href="{h}">{ui(ic, "mm-icon")}<span><b>{E(t)}</b><small>{E(d)}</small></span>{ui("arrow")}</a>'
    return section(f'<div class="related-grid">{cards}</div>', "related", head=("Works well with", "Related services", ""))


def cta_band(title="Ready to add this to your customer’s stack?", text="Talk to our presales team about the design, or start your partner enquiry today."):
    return (f'<section class="cta-band"><div class="container cta-inner"><div><h2>{title}</h2><p>{text}</p></div>'
            f'<div class="cta-actions">{btn("become-a-partner.html", "Become a partner")}'
            f'{btn("contact.html#enquiry", "Talk to presales", "light", False)}</div></div></section>')


def plan_cards(cards, featured=None, note_html=""):
    """Tall plan cards: tag, plan name, speed or size, price pill, inclusions, CTA and CIS link.
    cards: list of dicts with tag, name, spec, price, unit, suits, incl (list), cis (html), badge (optional)."""
    out = []
    for i, c in enumerate(cards):
        feat_cls = " plan-card--featured" if i == featured else ""
        badge = f'<span class="plan-badge">{E(c["badge"])}</span>' if c.get("badge") else ""
        incl = "".join(f'<li>{ui("check")}<span>{x}</span></li>' for x in c.get("incl", []))
        out.append(f'''<article class="plan-card{feat_cls}">{badge}<p class="plan-tag">{c["tag"]}</p>
<h3 class="plan-name">{c["name"]}</h3><p class="plan-spec">{c["spec"]}</p>
<div class="plan-price"><b>{c["price"]}</b><span>{c["unit"]}</span></div>
<p class="plan-suits">{c.get("suits", "")}</p>
<p class="plan-incl-title">Included</p><ul class="plan-incl">{incl}</ul>
<a class="btn btn-primary plan-cta" href="{c.get("href", "contact.html#enquiry")}">{E(c.get("cta", "Quote this plan"))}{ui("arrow")}</a>
<p class="plan-cis">{c.get("cis", "")}</p></article>''')
    return f'<div class="plan-cards">{"".join(out)}</div>{note_html}'


def deal_cards(cards):
    """Offer cards: media tile, category label, title, text, fine print and a full-width CTA."""
    out = []
    for c in cards:
        out.append(f'''<article class="deal-card"><div class="deal-media">{c["media"]}</div>
<p class="deal-cat">{E(c["cat"])}</p><h3 class="deal-title">{c["title"]}</h3><div class="deal-text">{c["text"]}</div>
<p class="deal-fine">{c.get("fine", "")}</p><a class="btn btn-primary deal-cta" href="{c["href"]}">{E(c["cta"])}{ui("arrow")}</a></article>''')
    return f'<div class="deal-grid">{"".join(out)}</div>'


def section_tabs(body_html):
    """A sticky tab bar built from the sections on a page that have an id and an eyebrow."""
    import re
    found = re.findall(r'<section class="section[^"]*" id="([^"]+)"><div class="container"><div class="section-head"><span class="accent-bar"></span><p class=eyebrow>([^<]+)</p>', body_html)
    if len(found) < 3:
        return ""
    links = "".join(f'<a href="#{i}">{t}</a>' for i, t in found)
    return f'<nav class="section-tabs" aria-label="On this page"><div class="container"><div class="tabs-track">{links}</div></div></nav>'


def note(text, kind="warn"):
    return f'<div class="note note--{kind}">{ui("alert")}<p>{text}</p></div>'
