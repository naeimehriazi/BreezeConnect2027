"""Build every page of the Breeze Connect site into the breeze-connect folder.

Usage (from the breeze-connect folder):  python3 src/build.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from pages_home import home
import pages_services as s
import pages_other as o
from pages_portal import portal

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PAGES = {
    "index.html": home,
    "business-nbn.html": s.business_nbn,
    "mobile-data.html": s.mobile_data,
    "3cx-hosted.html": s.bcx,
    "hosted-pbx.html": s.hosted_pbx,
    "sip-trunks.html": s.sip,
    "teams-calling.html": s.teams,
    "teams-rooms.html": s.teams_rooms,
    "inbound-numbers.html": s.inbound,
    "sms-broadcasting.html": s.sms,
    "wholesale-voip.html": s.wholesale,
    "pro-services.html": s.pro,
    "3cx-phone-system.html": s.three_cx,
    "connected-clinic.html": o.clinic,
    "partners.html": o.partners,
    "partner-portal.html": portal,
    "become-a-partner.html": o.become,
    "contact.html": o.contact,
    "support.html": o.support,
    "policies.html": o.policies,
    "about.html": o.about,
}

if __name__ == "__main__":
    for name, fn in PAGES.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(fn())
    print(f"Built {len(PAGES)} pages")
