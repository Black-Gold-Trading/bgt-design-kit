---
name: bgt-design
description: "Black Gold Trading's design system for pages outside its website. Use it whenever you build or change a web page, funnel page, landing page or page section for Black Gold Trading (BGT), including anything for GHL (GoHighLevel), so it looks like blackgoldtrading.ai: its colors, fonts, components and sections, checked before you hand it over."
---

# BGT design kit 1.0.1

For any page or part of a page for Black Gold Trading: GHL funnel pages, landing pages, sections to paste into GHL.

1. Read `BGT-DESIGN-KIT.md` in this folder before writing anything. Its rules aren't suggestions: they're how every BGT
   page stays consistent, and the checker enforces them.
2. Start from `template.html` (a whole page) or the guide's sections and components. Change the words; keep the markup
   and classes. Lay things out with the layout classes in `classes.txt`, and use no class that isn't there.
3. Write the page to a file and run `python3 scripts/check_page.py <file>` from this folder. Fix every error and run it
   again until it reports none; look at each warning.
4. If you can render HTML (a browser, Playwright), look at the page 320 and 390 pixels wide: nothing may scroll sideways
   and every button must be easy to tap.
5. Hand over two things: `bgt.css` from this folder, unchanged, for the page's custom CSS in GHL, and the HTML inside
   `<body>`, for one custom code element. Say which kit version they're from (bgt.css's first line).

When someone asks for something the design system doesn't have (another color or font, a new kind of section, a
different look), say so, and suggest they report it through Slack's Issues list ("Report an Issue") so it can be added
to the design system, rather than inventing it on the page.
