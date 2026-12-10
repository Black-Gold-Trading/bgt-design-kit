#!/usr/bin/env python3
"""BGT design kit 1.0.1: checks a page against the kit's rules before anyone pastes it into GHL.

    python3 scripts/check_page.py page.html [another.html ...] [--kit <folder>] [--json]

It reads the kit's classes.txt and bgt.css from the folder above this script (the skill's own folder), or from beside
it or the current folder when the files sit side by side (a ChatGPT or Grok project), or from --kit <folder>. It
prints each problem with its line, and exits 1 if there is an error. Errors break the design system (a class bgt.css doesn't have, a color or a
font typed in by hand, a missing viewport tag); warnings are worth a look. Python 3.8 or later, nothing else: it runs
in the sandboxes of Claude, ChatGPT and Gemini as well as on a computer.
"""

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote_plus

KIT_VERSION = "1.0.1"

STAMP = re.compile(r"/\*! BGT design kit (\d+\.\d+\.\d+)")
COLOR = re.compile(r"#[0-9a-fA-F]{3,8}\b|\b(?:rgba?|hsla?|hwb|lab|lch|oklab|oklch|color)\(")
PAINT_ATTRIBUTES = ("fill", "stroke", "color", "bgcolor", "stop-color")
PAINT_KEYWORDS = {"none", "currentcolor", "inherit", "transparent"}
OBSOLETE = {"font", "center", "marquee", "blink"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
CLIPS = {"overflow-x-clip", "overflow-clip", "overflow-hidden"}
WIDE = {"engraving-rosette"}
ICON_CLASS = re.compile(r"^lucide(-[\w-]+)?$")


class Kit:
    def __init__(self, classes, version, font_families):
        self.classes = set(classes)
        self.version = version
        self.font_families = set(font_families)


def google_families(href):
    return [unquote_plus(name) for name in re.findall(r"family=([^:&]+)", href)]


def version_tuple(version):
    return tuple(int(part) for part in version.split("."))


class PageChecker(HTMLParser):
    def __init__(self, kit):
        super().__init__(convert_charrefs=True)
        self.kit = kit
        self.errors = []
        self.warnings = []
        self.full_page = False
        self.kit_stylesheet = False
        self.has_viewport = False
        self.html_lang = None
        self.h1_lines = []
        self.style_start = None
        self.style_text = []
        self.open_elements = []
        self.open_tags = []

    def error(self, line, message):
        self.errors.append((line, message))

    def warning(self, line, message):
        self.warnings.append((line, message))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs, closed=True)

    def handle_starttag(self, tag, attrs, closed=False):
        line = self.getpos()[0]
        attributes = {name: (value or "") for name, value in attrs}
        classes = set(attributes.get("class", "").split())
        if classes & WIDE and not any(CLIPS & ancestor for ancestor in self.open_elements):
            self.error(line, "An engraved medallion reaches past the screen's sides: put it inside the page's "
                             '<div class="overflow-x-clip"> wrapper (template.html), or a phone scrolls sideways.')
        if not closed and tag not in VOID:
            self.open_elements.append(classes)
            self.open_tags.append(tag)
        if tag in ("html", "head", "body"):
            self.full_page = True
        if tag == "html":
            self.html_lang = attributes.get("lang")

        if "class" in attributes:
            unknown = []
            for name in attributes["class"].split():
                if name not in self.kit.classes and not ICON_CLASS.match(name) and name not in unknown:
                    unknown.append(name)
            for name in unknown:
                self.error(line, f'bgt.css has no class "{name}". Use one from classes.txt (the guide shows which go together).')

        if "style" in attributes:
            self.warning(line, "An inline style: use the kit's classes instead, so the page stays in step with the design system.")
            self.check_css(attributes["style"], line)

        for name in PAINT_ATTRIBUTES:
            value = attributes.get(name, "").strip()
            if value and value.lower() not in PAINT_KEYWORDS and not value.lower().startswith("url("):
                self.error(line, f'{name}="{value}": colors come from the kit\'s classes (text-gold, bg-inset ...). An icon takes currentColor.')

        if tag in OBSOLETE:
            self.error(line, f"<{tag}> is obsolete HTML: use the kit's classes.")

        if tag == "meta" and attributes.get("name", "").lower() == "viewport":
            self.has_viewport = True

        if tag == "link":
            href = attributes.get("href", "")
            if re.search(r"(^|/)bgt\.css(\?|$)", href):
                self.kit_stylesheet = True
            elif "fonts.googleapis.com" in href:
                for family in google_families(href):
                    if family not in self.kit.font_families:
                        self.error(line, f'The font "{family}" isn\'t one of BGT\'s. bgt.css loads the kit\'s fonts itself.')
            elif re.search(r"typekit|fonts\.|\.woff2?\b|fontawesome", href, re.IGNORECASE):
                self.error(line, f"{href}: BGT's fonts come with bgt.css, and its icons are Lucide (the guide has them).")

        if tag == "img":
            if "alt" not in attributes:
                self.error(line, 'An <img> without alt: describe it, or alt="" if it is only decoration.')
            if "width" not in attributes or "height" not in attributes:
                self.warning(line, "An <img> without width and height: the page jumps as it loads. Give both (the picture's own size).")

        if tag == "iframe" and "title" not in attributes:
            self.warning(line, "An <iframe> without a title: screen readers announce it by its title.")

        if tag == "script" and not re.search(r"form_embed\.js(\?|$)", attributes.get("src", "")):
            self.warning(line, "A <script>: the kit's pages need none. Only GHL's own form embed script belongs here.")

        if tag == "a" and attributes.get("target") == "_blank" and "noopener" not in attributes.get("rel", ""):
            self.warning(line, 'A link opening a new tab needs rel="noopener".')

        if tag == "h1":
            self.h1_lines.append(line)

        if tag == "style":
            self.style_start = line
            self.style_text = []

    def handle_data(self, data):
        if self.style_start is not None:
            self.style_text.append(data)

    def handle_endtag(self, tag):
        if tag in self.open_tags:
            while self.open_tags:
                self.open_elements.pop()
                if self.open_tags.pop() == tag:
                    break
        if tag != "style" or self.style_start is None:
            return
        css = "".join(self.style_text)
        line = self.style_start
        self.style_start = None
        stamp = STAMP.search(css)
        if stamp:
            self.kit_stylesheet = True
            if version_tuple(stamp.group(1)) < version_tuple(self.kit.version):
                self.warning(line, f"This bgt.css is from kit {stamp.group(1)}; the latest is {self.kit.version}. Paste the new one.")
            return
        self.warning(line, "Extra CSS in a <style> block: the kit can only vouch for its own classes. Use them instead where you can.")
        self.check_css(css, line)

    def check_css(self, css, line):
        css = re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)
        color = COLOR.search(css)
        if color:
            self.error(line, f"A color typed in by hand ({color.group(0)}...): use the kit's color classes, which follow the design system.")
        if re.search(r"font-family\s*:", css, re.IGNORECASE):
            self.error(line, "A font-family set by hand: the type roles (type-title, type-body ...) and font-sans/font-display/font-mono set the fonts.")
        if re.search(r"@import|@font-face", css, re.IGNORECASE):
            self.error(line, "Fonts or stylesheets loaded by hand: bgt.css brings the kit's fonts.")

    def finish(self):
        self.close()
        for line in self.h1_lines[1:]:
            self.error(line, "A second <h1>: a page has one. Use <h2> (type-title) for sections.")
        if self.full_page:
            if not self.has_viewport:
                self.error(1, 'No <meta name="viewport" content="width=device-width, initial-scale=1">: without it a phone shows the desktop page, shrunk.')
            if not self.html_lang:
                self.warning(1, 'No lang on <html>: add lang="en".')
            if not self.kit_stylesheet:
                self.error(1, 'No bgt.css: link it (<link rel="stylesheet" href="bgt.css">) or paste it into a <style>.')
            if not self.h1_lines:
                self.error(1, "No <h1>: a page has exactly one, its main headline (type-display).")
        return {
            "errors": [{"line": line, "message": message} for line, message in sorted(self.errors)],
            "warnings": [{"line": line, "message": message} for line, message in sorted(self.warnings)],
        }


def check_page(html, kit):
    """Checks one page, or one fragment of a page (what goes in a GHL custom code element), against the kit."""
    checker = PageChecker(kit)
    checker.feed(html)
    return checker.finish()


def find_kit(given=None):
    """The folder holding the kit's classes.txt and bgt.css."""
    here = Path(__file__).resolve().parent if "__file__" in globals() else Path.cwd()
    folders = [Path(given)] if given else [here.parent, here, Path.cwd()]
    for folder in folders:
        if (folder / "classes.txt").is_file() and (folder / "bgt.css").is_file():
            return folder
    raise SystemExit("Can't find the kit's classes.txt and bgt.css: put them beside this script, or pass --kit <folder>.")


def read_kit(folder):
    """The kit in a folder: its classes.txt and bgt.css."""
    folder = Path(folder)
    classes = [name for name in (folder / "classes.txt").read_text(encoding="utf-8").split("\n") if name]
    css = (folder / "bgt.css").read_text(encoding="utf-8")
    fonts = re.search(r'@import url\("([^"]+)"\)', css)
    return Kit(classes, KIT_VERSION, google_families(fonts.group(1) if fonts else ""))


def main(arguments):
    as_json = "--json" in arguments
    kit_folder = None
    files = []
    rest = iter(arguments)
    for argument in rest:
        if argument == "--kit":
            kit_folder = next(rest, None)
        elif argument != "--json":
            files.append(argument)
    if not files:
        print("Usage: python3 check_page.py page.html [another.html ...] [--kit <folder>] [--json]", file=sys.stderr)
        return 2
    kit = read_kit(find_kit(kit_folder))
    reports = {file: check_page(Path(file).read_text(encoding="utf-8"), kit) for file in files}
    errors = sum(len(report["errors"]) for report in reports.values())
    warnings = sum(len(report["warnings"]) for report in reports.values())
    if as_json:
        print(json.dumps(reports, indent=2))
    else:
        for file, report in reports.items():
            for problem in report["errors"]:
                print(f"{file}:{problem['line']}: error: {problem['message']}")
            for problem in report["warnings"]:
                print(f"{file}:{problem['line']}: warning: {problem['message']}")
        print(f"{errors} error{'' if errors == 1 else 's'}, {warnings} warning{'' if warnings == 1 else 's'} (BGT design kit {KIT_VERSION})")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
