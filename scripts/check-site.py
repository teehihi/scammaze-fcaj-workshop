"""Validate the generated FCAJ documentation for a given Hugo base URL."""

import argparse
import json
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.links = []
        self.options = set()
        self.sidebar = []
        self.navigation = {}
        self.lang = None
        self.feed(html)

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "html":
            self.lang = attrs.get("lang")
        if tag == "option" and attrs.get("value"):
            self.options.add(attrs["value"])
        if tag == "li" and attrs.get("data-nav-id"):
            self.sidebar.append(attrs["data-nav-id"])
        for attr in ("href", "src"):
            if attrs.get(attr):
                self.links.append(attrs[attr])
        classes = (attrs.get("class") or "").split()
        for css_class in ("nav-prev", "nav-next"):
            if css_class in classes:
                self.navigation[css_class] = attrs.get("href")


SECTIONS = (
    "1-worklog", "2-proposal", "3-blogsposted", "4-eventparticipated",
    "5-workshop", "6-self-evaluation", "7-feedback",
)
WORKSHOP = (
    "workshop-overview", "prerequiste", "understanding-scammaze", "architecture",
    "local-development", "aws-preparation", "s3-cloudfront", "api-gateway-lambda",
    "dynamodb-cognito", "security", "monitoring-and-cost", "testing",
    "troubleshooting", "cleanup", "results",
)
BASE_URL = "https://teehihi.github.io/scammaze-fcaj-workshop/"


def report_routes():
    children = {
        SECTIONS[0]: [f"1.{n}-week{n}" for n in range(1, 13)],
        SECTIONS[2]: [f"3.{n}-blog{n}" for n in range(1, 4)] + ["3.4-kiroween"],
        SECTIONS[3]: ["4.1-event1", "4.2-event2"],  # Event 3 is still a draft.
        SECTIONS[4]: [f"5.{n}-{name}" for n, name in enumerate(WORKSHOP, 1)],
    }
    routes = [""]
    for section in SECTIONS:
        routes.append(f"{section}/")
        routes.extend(f"{section}/{child}/" for child in children.get(section, []))
    return routes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--base-url", default=BASE_URL)
    args = parser.parse_args()
    base = args.base_url.rstrip("/") + "/"
    output = args.output
    origin = urlsplit(base)
    routes = report_routes()
    errors = []
    pages = {}
    documents = {}

    def expect(ok, message):
        if not ok:
            errors.append(message)

    def local_target(reference, current_url):
        resolved = urlsplit(urljoin(current_url, reference))
        if (resolved.scheme, resolved.netloc) != (origin.scheme, origin.netloc):
            return None
        path = unquote(resolved.path)
        if not path.startswith(origin.path):
            errors.append(f"{current_url}: {reference} escapes {origin.path}")
            return None
        path = path.removeprefix(origin.path)
        file = output / path
        if path.endswith("/") or file.is_dir():
            file /= "index.html"
        return file, unquote(resolved.fragment)

    for file in output.rglob("*.html"):
        html = file.read_text(encoding="utf-8")
        pages[file] = Page(html)
        documents[file] = html

    for lang, prefix in (("en", ""), ("vi", "vi/")):
        urls = [urljoin(base, prefix + route) for route in routes]
        expected_paths = [urlsplit(url).path for url in urls]
        index_file = output / prefix / "index.json"
        try:
            entries = json.loads(index_file.read_text(encoding="utf-8"))
            indexed = {entry["uri"] for entry in entries if entry["title"] and entry["content"]}
            expect(indexed == set(expected_paths) and len(entries) == len(indexed),
                   f"{index_file}: expected one searchable entry for each {lang} report page")
        except (OSError, ValueError, KeyError, TypeError) as error:
            errors.append(f"{index_file}: {error}")

        for index, route in enumerate(routes):
            slug = prefix + route
            file = output / slug / "index.html"
            page = pages.get(file)
            if page is None:
                errors.append(f"Missing {file}")
                continue
            expect(page.lang == lang, f"{slug}: expected lang={lang}")
            expect(page.sidebar == expected_paths[1:], f"{slug}: sidebar missing or out of order")
            expect(page.options == {urljoin(base, route), urljoin(base, "vi/" + route)},
                   f"{slug}: incorrect translation options")
            expect({"search-by", "sidebar", "logo"} <= page.ids, f"{slug}: missing Learn UI")
            expect(index == 0 or "breadcrumbs" in page.ids, f"{slug}: missing breadcrumbs")
            expected_nav = {}
            if index > 0:
                expected_nav["nav-prev"] = expected_paths[index - 1]
            if index + 1 < len(routes):
                expected_nav["nav-next"] = expected_paths[index + 1]
            expect(page.navigation == expected_nav, f"{slug}: incorrect previous/next links")
            search_base = re.search(r'\bvar\s+baseurl\s*=\s*"([^"]+)"', documents[file])
            expect(search_base and search_base[1] == urlsplit(urljoin(base, prefix)).path,
                   f"{slug}: incorrect search URL")

    linked_css = set()
    for file, page in pages.items():
        current = file.relative_to(output).as_posix().removesuffix("index.html")
        url = urljoin(base, current)
        for reference in page.links + list(page.options):
            target = local_target(reference, url)
            if target is None:
                continue
            target_file, fragment = target
            expect(target_file.is_file(), f"{current}: missing {reference}")
            if fragment and target_file in pages:
                expect(fragment in pages[target_file].ids, f"{current}: missing anchor {reference}")
            if target_file.suffix == ".css" and target_file.is_file():
                linked_css.add(target_file)

    for file in linked_css:
        current = file.relative_to(output).as_posix()
        for reference in re.findall(r"""url\(\s*["']?([^"'\s)]+)""", file.read_text(encoding="utf-8")):
            target = local_target(reference, urljoin(base, current))
            if target is not None:
                expect(target[0].is_file(), f"{current}: missing CSS asset {reference}")

    if errors:
        raise SystemExit("\n".join(dict.fromkeys(errors)))
    print(f"Validated {len(routes)} pages per language, both search indexes, navigation, "
          f"and internal links/assets for {base}")


if __name__ == "__main__":
    main()
