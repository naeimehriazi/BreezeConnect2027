"""Partner portal page and the interactive tour, which the homepage also shows.
The markup lives in portal-page.html and portal-tour.html so it is easy to edit."""
import re

from kit import *


def fill_icons(body):
    body = re.sub(r"\{\{ui:([\w-]+)\}\}", lambda m: ui(m[1]), body)
    body = re.sub(r"\{\{feat:([\w-]+)\}\}", lambda m: feat(m[1]), body)
    body = re.sub(r"\{\{t:([\w-]+)\}\}", r'<svg class="icon" aria-hidden="true"><use href="#t-\1"/></svg>', body)
    return body


def portal_tour():
    return fill_icons(read_src("portal-tour.html"))


def portal():
    body = read_src("portal-page.html").replace("{{portal_mock}}", read_src("portal-mock.html"))
    body = fill_icons(body.replace("{{portal_tour}}", read_src("portal-tour.html")))
    return page("partner-portal", "Partner portal tour | Breeze Connect",
                "Take an interactive tour of the Breeze Connect partner portal: customers, commissions and nbn site checks in one place.", body)
