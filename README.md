# BGT design kit 1.0.3

Black Gold Trading's design system, packaged for AI assistants. Give it to yours (Claude, ChatGPT, Gemini, Grok) and
the pages it builds for BGT, such as GHL funnel pages, landing pages and sections, come out looking like
blackgoldtrading.ai: the same colors, fonts, buttons and sections, checked before you get them.

It's made from the same files as the website, and a new version appears here on its own whenever the design system
changes.

**See it:** [the design system's page](https://black-gold-trading.github.io/bgt-design-kit/) shows every color, font, icon, component and page section, with the
HTML for each.

**Get it:** [bgt-design.zip](https://github.com/Black-Gold-Trading/bgt-design-kit/releases/latest/download/bgt-design.zip) (the whole kit, for your assistant's Skills) · the guide on its own:
[BGT-DESIGN-KIT.md](https://raw.githubusercontent.com/Black-Gold-Trading/bgt-design-kit/main/bgt-design/BGT-DESIGN-KIT.md) and [bgt.css](https://raw.githubusercontent.com/Black-Gold-Trading/bgt-design-kit/main/bgt-design/bgt.css)

## Set it up once

**Claude:** download `bgt-design.zip`. On claude.ai or the Claude app, check that **Settings**, then **Capabilities**,
has **Code execution and file creation** turned on. Then open **Customize**, then **Skills**, choose **+**, **Create
skill** and **Upload a skill**, upload the zip and turn the skill on. (Newer versions of Claude put this under
**Plugins** in the sidebar: **Add**, then **Upload**.)

**ChatGPT:** download `bgt-design.zip`, then in ChatGPT open **Skills**, add a new one and upload the zip. If you
don't have Skills on your plan, make a **Project** called "BGT pages" instead: unzip the kit, add `BGT-DESIGN-KIT.md`,
`bgt.css`, `template.html`, `classes.txt` and `scripts/check_page.py` as the project's files, and paste the
instructions below into the project's instructions.

**Gemini:** on the web or the Mac app, open **Settings**, then **Skills**, and upload `bgt-design.zip`. (Gems are
being retired, so use Skills rather than a Gem.) Without Skills, attach `BGT-DESIGN-KIT.md` and `bgt.css` to the chat
and paste the instructions below.

**Grok:** on grok.com, open **Skills** and import `bgt-design.zip`. If Grok says it can't find `SKILL.md` in it,
import [bgt-design-files.zip](https://github.com/Black-Gold-Trading/bgt-design-kit/releases/latest/download/bgt-design-files.zip) instead: the same files, without the folder. Without Skills, make a
**Project** with the same files as ChatGPT's and paste the instructions below.

**An assistant that reads links** (Viktor in Slack, for one): give it these two links and the instructions below, and
ask it to read both before any BGT page. They always serve the newest kit, so it never needs updating:

- https://raw.githubusercontent.com/Black-Gold-Trading/bgt-design-kit/main/bgt-design/BGT-DESIGN-KIT.md
- https://raw.githubusercontent.com/Black-Gold-Trading/bgt-design-kit/main/bgt-design/bgt.css

**Any other assistant:** attach `BGT-DESIGN-KIT.md` and `bgt.css` to the chat and paste the instructions below.

The instructions, for a project, a chat without Skills or an assistant that reads links:

```text
For any web page, funnel page, landing page or page section for Black Gold Trading (BGT), follow BGT-DESIGN-KIT.md
exactly: build from template.html and the guide's sections and components, use only the classes bgt.css has
(classes.txt), and run check_page.py on the page and fix every error before you hand it over. Hand over bgt.css
unchanged and the page's HTML.
```

## Using it

Ask for the page as you normally would, for example "Build a GHL page for the Power Plays webinar on January 15, with
the registration form". You get two things back:

1. `bgt.css`, which goes into the page's custom CSS in GHL (the page's Settings).
2. The page's HTML, which goes into one Custom Code element in a full-width section.

Then open the page on your phone before it goes live. The guide's "Page setup for GHL" has the details.

## Staying current

Every file says which version it is (this page's title, and the first line of `bgt.css`). When the version here is
newer than yours, download the zip again, delete the old skill and upload the new one (in a project, replace its
files). To hear about new versions, sign in to GitHub and choose **Watch**, then **Custom**,
then **Releases** on this page.

## Want something the kit doesn't have?

Don't make it up on the page: suggest it through Slack's Issues list ("Report an Issue"), with a screenshot or a
sample page that shows it. A new color, section or component the tech team takes on goes into the design system
itself, is checked against the website, and then reaches the website and the next version of this kit together.
