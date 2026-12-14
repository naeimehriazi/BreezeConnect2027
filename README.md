# Breeze Connect website (new style)

A static, 21-page website for Breeze Connect, built for Australian IT resellers and MSPs. Every menu, card and footer link points at the new-style pages in this folder. Only portals, status pages, Leader pages and the full legal terms link out to live sites.

## Open it

Double-click `index.html`. No server or install is needed.

## Pages

| Area | Pages |
| --- | --- |
| Home | `index.html` |
| Services | `business-nbn.html`, `mobile-data.html`, `3cx-hosted.html`, `hosted-pbx.html`, `sip-trunks.html`, `wholesale-voip.html`, `teams-calling.html`, `teams-rooms.html`, `inbound-numbers.html`, `sms-broadcasting.html`, `pro-services.html`, `3cx-phone-system.html` |
| Use case | `connected-clinic.html` (photo cards plus an interactive floor plan) |
| Partners | `partners.html`, `partner-portal.html` (interactive tour with sample data), `become-a-partner.html` |
| Support and company | `support.html` (migration checklist), `policies.html` (all 34 CIS documents), `contact.html`, `about.html` |

Critical Information Summaries are served locally from `cis/`.

## Edit and rebuild

Pages are generated from Python so the header, mega menus and footer stay identical everywhere.

```
python3 src/build.py
```

- `src/kit.py`: icons, mock-up imagery, header, mega menus, footer and section helpers
- `src/pages_home.py`: homepage and the connected-clinic cards
- `src/pages_services.py`: the 12 service pages (prices from the CIS documents)
- `src/pages_portal.py`, `src/portal-page.html`, `src/portal-mock.html`: partner portal page and the illustrated portal
- `src/portal-tour.html`: the interactive portal, shown on the homepage and the partner portal page
- `src/pages_other.py`: clinic, partners, become a partner, contact, support, policies and about

## Needs confirming before launch

- **Photography.** Images are illustrated device mock-ups standing in for photos. Replace them with licensed photography.
- **Forms.** There is no form backend. The enquiry forms open the visitor's email app addressed to help@breezeconnect.com.au. Connect a CRM or form service before launch.
- **Legal pages.** The Standard Form of Agreement, complaints and financial hardship documents still live on the current site (`/our-policies-and-terms/`). Move them across or keep the link.
- **Brand values.** Colours and logo come from Ben's draft and the logo file. Confirm against the official brand guidelines.
- **Mobile data prices.** Taken from the live website. There is no CIS for mobile data, so confirm them.
- **Claims left out until verified:** SLA percentages, customer counts, Equinix, ISO and SOC certifications, commission figures, "first port free", the testimonial, partner tiers and memberships, network coverage figures, data banking and the 4-hour eSLA.
- **Business hours** in the footer and contact page (Monday to Friday, 9:00 am to 5:30 pm Adelaide time) should be confirmed.
