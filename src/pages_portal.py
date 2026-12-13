"""Partner portal page. The markup lives in portal-page.html so the tour is easy to edit."""
import re

from kit import *


def portal():
    body = read_src("portal-page.html").replace("{{portal_mock}}", read_src("portal-mock.html"))
    body = re.sub(r"\{\{ui:([\w-]+)\}\}", lambda m: ui(m[1]), body)
    body = re.sub(r"\{\{feat:([\w-]+)\}\}", lambda m: feat(m[1]), body)
    body = re.sub(r"\{\{t:([\w-]+)\}\}", r'<svg class="icon" aria-hidden="true"><use href="#t-\1"/></svg>', body)
    return page("partner-portal", "Partner portal tour | Breeze Connect",
                "Take an interactive tour of the Breeze Connect partner portal: customers, commissions and nbn site checks in one place.", body)
