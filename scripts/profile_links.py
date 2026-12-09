"""Point website links in the bundled PDFs to the current GitHub Pages deployment."""

from io import BytesIO
from os import environ
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

from pypdf import PdfWriter
from pypdf.generic import NameObject, TextStringObject

ROOT = Path(__file__).resolve().parents[1] / "dist"
CLUB_HOST = "shah-alam-city-fc.latifi-bakhra85.chatgpt.site"


def update_links(profile, base_url):
    writer = PdfWriter(clone_from=BytesIO(profile.read_bytes()))
    updated = False
    for page in writer.pages:
        for annotation in page.get("/Annots", []):
            action = annotation.get_object().get("/A")
            if not action:
                continue
            action = action.get_object()
            uri = urlsplit(str(action.get("/URI", "")))
            if uri.hostname != CLUB_HOST:
                continue
            path = uri.path.lstrip("/")
            if (ROOT / (path + ".html")).is_file():
                path += ".html"
            dest = base_url + "/" + urlunsplit(("", "", path, uri.query, uri.fragment))
            action[NameObject("/URI")] = TextStringObject(dest)
            updated = True
    if updated:
        temporary = profile.with_suffix(".tmp")
        writer.write(str(temporary))
        temporary.replace(profile)


if __name__ == "__main__":
    base = environ["SITE_BASE_URL"].rstrip("/")
    if not urlsplit(base).hostname:
        raise ValueError("SITE_BASE_URL must be the full public website address.")
    for pdf in sorted((ROOT / "assets" / "club-profile").glob("*.pdf")):
        update_links(pdf, base)
