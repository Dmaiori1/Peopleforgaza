#!/usr/bin/env python3
"""Offline static-site checks. Run: python3 scripts/check_site.py [site-root]"""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys
import re

def css_urls(value):
    """Extract literal url() references, not escaped URLs or full CSS syntax."""
    value = re.sub(r"/\*.*?\*/", "", value, flags=re.S)
    return [match.group(2).strip() for match in re.finditer(
        r"""url\(\s*(['"]?)(.*?)\1\s*\)""", value, flags=re.I | re.S)]

def image_candidate_urls(value):
    """Extract srcset URLs; descriptor validity and media selection need browser checks."""
    value = value or ""
    whitespace = " \t\n\r\f"
    position, urls = 0, []
    while position < len(value):
        while position < len(value) and value[position] in whitespace + ",":
            position += 1
        start = position
        while position < len(value) and value[position] not in whitespace:
            position += 1
        url = value[start:position]
        if not url:
            break
        # Commas inside a URL are significant; only trailing commas separate it.
        urls.append(url.rstrip(","))
        if url.endswith(","):
            continue
        in_parentheses = False
        while position < len(value):
            character = value[position]
            position += 1
            if character == "(": in_parentheses = True
            elif character == ")": in_parentheses = False
            elif character == "," and not in_parentheses: break
    return urls

class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.ids, self.links, self.errors = set(), [], []
        self.lang = self.direction = None
        self.main = self.h1 = 0
        self.main_depth = 0
        self.in_style = False
        self.feed(source)
    def handle_starttag(self, tag, attrs):
        # HTMLParser uses None for valueless attributes; HTML treats their value
        # as empty. Normalize before string operations and diagnostic formatting.
        a = {name: value if value is not None else "" for name, value in attrs}
        # Converting to a dict discards duplicate values. Reject ambiguity before
        # validating the surviving URL, identity, language or style attributes.
        if len(a) != len(attrs):
            self.errors.append("duplicate HTML attribute requires review")
        if tag == "style": self.in_style = True
        if a.get("style"):
            self.links.extend(css_urls(a["style"]))
        if any(name.startswith("on") for name in a):
            self.errors.append("inline event handler requires privacy/security review")
        if tag == "meta" and a.get("http-equiv", "").lower() == "refresh":
            self.errors.append("automatic refresh/redirect requires review")
        if tag == "base":
            self.errors.append("document base URL/target requires navigation and privacy review")
        if tag in ("a", "area") and "ping" in a:
            self.errors.append("hyperlink auditing requires privacy/security review")
        if tag == "html":
            self.lang, self.direction = a.get("lang"), a.get("dir")
        if "id" in a:
            if a["id"] in self.ids:
                self.errors.append("duplicate id: " + a["id"])
            self.ids.add(a["id"])
        if tag == "main":
            self.main += 1
            self.main_depth += 1
        if tag == "h1":
            self.h1 += 1
            if not self.main_depth: self.errors.append("h1 outside main landmark")
        if tag in ("a", "area", "link") and "href" in a: self.links.append(a["href"])
        if tag in ("form", "input", "textarea", "select"):
            self.errors.append("data collection control requires safety review: " + tag)
        if tag == "script":
            self.errors.append("script requires privacy/security review")
        if tag == "img" and "src" in a: self.links.append(a["src"])
        if tag in ("img", "source") and "srcset" in a:
            self.links.extend(image_candidate_urls(a["srcset"]))
        if tag == "img" and "alt" not in a:
            self.errors.append("image missing alt")
        if tag in ("iframe", "object", "embed"):
            self.errors.append("embedded third-party content requires review")

    def handle_endtag(self, tag):
        if tag == "main": self.main_depth = max(0, self.main_depth - 1)
        if tag == "style": self.in_style = False
    def handle_data(self, data):
        if self.in_style:
            self.links.extend(css_urls(data))

def check(root):
    root = Path(root).resolve()
    paths = sorted(root.glob("*.html"))
    errors = []
    if not paths: return ["no root HTML pages found"]
    pages = {}
    for path in paths:
        if path.is_symlink():
            errors.append(path.name + ": HTML symlink requires review")
            continue
        try:
            source = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            errors.append(path.name + ": unable to read UTF-8 HTML file")
            continue
        pages[path.resolve()] = Page(source)
    for path, page in pages.items():
        name = path.name
        errors.extend(name + ": " + e for e in page.errors)
        if not (page.lang or "").strip(" \t\n\r\f"):
            errors.append(name + ": missing document language")
        if ((page.lang or "").lower().split("-")[0] == "ar"
                and (page.direction or "").lower() != "rtl"):
            errors.append(name + ": Arabic document needs RTL")
        if page.main != 1: errors.append(name + ": expected one main landmark")
        if page.h1 != 1: errors.append(name + ": expected one h1")
        for href in page.links:
            try:
                url = urlsplit(href)
            except ValueError:
                errors.append(name + ": malformed link URL")
                continue
            if url.scheme or url.netloc:
                if url.scheme not in ("https", "mailto", "tel"):
                    errors.append(name + ": unsupported or insecure link scheme")
                continue
            local_path = unquote(url.path)
            if "\0" in local_path:
                errors.append(name + ": malformed local link path")
                continue
            try:
                if local_path.startswith("/"):
                    target = (root / local_path.lstrip("/")).resolve()
                else:
                    target = (path.parent / local_path).resolve() if local_path else path
                if (local_path.endswith("/")
                        or local_path.rsplit("/", 1)[-1] in (".", "..")):
                    target = (target / "index.html").resolve()
            except (OSError, RuntimeError):
                errors.append(name + ": unable to resolve local link target")
                continue
            if not target.is_relative_to(root):
                errors.append(name + ": link escapes site root")
                continue
            if not target.is_file():
                errors.append(name + ": missing link target " + href)
            elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                errors.append(name + ": missing fragment " + href)
    return errors

if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    errors = check(root)
    for error in errors: print("FAIL:", error)
    if errors: sys.exit(1)
    print("PASS: static links, landmarks, languages, images and closed data collection")
