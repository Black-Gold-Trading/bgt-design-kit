# BGT design kit 1.0.3

Black Gold Trading's design system, for pages built outside the website: GHL funnel pages, landing pages, anything an
AI assistant writes for BGT. Everything here comes from the same files the website is built from, so a page made with
it looks like blackgoldtrading.ai and stays that way.

**For the person:** give your assistant this file and `bgt.css` (in Claude, the `bgt-design` skill already has them;
for ChatGPT, Gemini and Grok, the setup steps and the newest kit are at https://github.com/Black-Gold-Trading/bgt-design-kit), then ask for the page as you
normally would. The assistant builds it from the sections and components below, checks it,
and hands you two things to paste into GHL: `bgt.css` and the page's HTML. Everything below, as it looks:
https://black-gold-trading.github.io/bgt-design-kit/. Want something the kit doesn't have? See "Changing the design system" at the end: don't make it up on the
page.

**For the assistant:** follow the rules exactly. They are what keeps every BGT page consistent, and they are checked.

## Rules

1. **Only bgt.css's classes.** Style everything with the classes in `classes.txt`: no `style` attributes, no `<style>`
   blocks, no other CSS framework, no Tailwind CDN. A class that isn't in `classes.txt` does nothing on the page.
2. **Only the design system's colors.** Use the color classes below (`text-gold`, `bg-inset`, `border-line-gold` …).
   Never a hex, rgb or named color, and never Tailwind's own palette (`bg-red-500` isn't there).
3. **Only the design system's type.** Headings and text take a type role (`type-display`, `type-title`, `type-body` …)
   and a color. Never set a font family; never go below 11px (`type-label` is the floor).
4. **Build from the sections and components below,** copying their markup and changing the words. Change classes only to
   lay things out (spacing, columns, alignment), with the layout classes `classes.txt` lists.
5. **Gold is emphasis, used sparingly.** In a title, wrap the words that matter in `<em>`: they turn metallic gold.
   One gold-filled button per section; the rest are secondary. Nothing else is filled gold.
6. **Phones first.** Most people open these pages on a phone. Write for 320px wide first and widen with `sm:` (640px),
   `md:` (768px) and `lg:` (1024px). Nothing may scroll sideways at 320 or 390 wide; buttons are at least 40px tall.
7. **One `<h1>` a page** (the hero's `type-display`), an `<h2>` (`type-title`) for each section, `<h3>` inside them.
   Every image has `alt`; every section is labelled by its heading (`aria-labelledby`).
8. **Icons are Lucide,** drawn as below with `currentColor`, sized with `size-*`. No other icon set, no emoji as icons.
9. **Real words only.** Don't invent facts, prices, dates or results. Performance claims (win rates, returns, "never a
   losing month") need a disclaimer next to them and a compliance check before they go live: don't add new ones. Every
   page ends with the footer and its disclosures.
10. **Check before you hand it over:** run `python3 scripts/check_page.py page.html` from the kit's folder (or
   `python3 check_page.py page.html` where the kit's files sit side by side, as in a project) and fix every error.
   Without a way to run it, go through "Before you hand it over" at the end by hand.

## Page setup

A complete page is `template.html`: the head, the sections inside `<main>`, then the footer. To put it on GHL:

1. In the funnel step's page, open its settings and paste all of `bgt.css` into the page's custom CSS. (Or paste it as
   the first thing in the custom code element, inside `<style>` … `</style>`.) It starts with a stamp naming the kit's
   version: keep it, it's how a page tells which version it has.
2. Give the page one full-width section with no padding and no background, holding one custom code element, and paste
   everything inside the template's `<body>` (the skip link, then the `overflow-x-clip` wrapper with `<main>` and the
   footer) into it. The wrapper clips the engraved medallions, which reach past the screen's sides: a section pasted
   on its own goes inside one too, or a phone scrolls sideways.
3. Embed the GHL form where the register section's placeholder is (the form's Embed code), and style the form in GHL's
   form builder with the values under "GHL forms".
4. Open the page on a phone before publishing.

`bgt.css` sets the page's background, text color and fonts itself. It loads the fonts from Google Fonts:
`https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,400&family=Courier+Prime:wght@400;700&family=JetBrains+Mono:wght@400&family=Mrs+Saint+Delafield:wght@400&family=Poppins:wght@300;400;500;600&display=swap`

## Fonts

| Class | Family | Weights |
|---|---|---|
| `font-sans` | Poppins | 300, 400, 500, 600 |
| `font-display` | Cormorant Garamond | 300, 400, 500, 400 italic |
| `font-mono` | JetBrains Mono | 400 |
| `font-typewriter` | Courier Prime | 400, 700 |
| `font-signature` | Mrs Saint Delafield | 400 |

## Colors

Each color is a class suffix: `text-{name}`, `bg-{name}` and `border-{name}` (and `hover:` for links and buttons).
The values are for reference only: write the class, never the value.

| Name | Value | What it is for |
|---|---|---|
| `gold-bright` | `#f0c96a` | hover/active text + top stop of every gold gradient. 12.5:1 / 11.6:1 |
| `gold` | `#d9a441` | THE accent: links, borders, diamonds, eyebrows' rules. 8.8:1 / 8.2:1 |
| `gold-deep` | `#a97c22` | bottom stop of gradients only — a fill, not a text color (4.9:1 on panel). |
| `canvas` | `#0b0a08` | page background |
| `inset` | `#070707` | image wells, video frames, form fields — sits *below* the canvas |
| `panel` | `#141414` | panel gradient (merges the prototype's 3 near-identical ones) |
| `fg` | `#f3ead8` | primary text, headings. 16.6:1 / 15.4:1 |
| `fg-soft` | `#bdb4a3` | body copy, eyebrows, ledes (Jordan's cream-soft). 9.6:1 / 9.0:1 |
| `fg-subtle` | `#a9a295` | captions, secondary details. 7.8:1 / 7.3:1 |
| `fg-muted` | `#8d877c` | the floor: disclaimers, mono hints, footnotes. 5.6:1 / 5.2:1 |
| `on-gold` | `#0b0a08` | text on gold fills. 8.8:1 on gold, 12.5:1 on gold-bright |
| `line-hairline` | `rgb(255 255 255 / 0.06)` |  |
| `line` | `rgb(255 255 255 / 0.12)` | default card border |
| `line-strong` | `rgb(255 255 255 / 0.2)` | inputs, ghost buttons at rest |
| `line-gold-subtle` | `rgb(217 164 65 / 0.18)` | chrome: header/sidebar edges |
| `line-gold` | `rgb(217 164 65 / 0.45)` | hover/active/emphasis borders |
| `highlight` | `rgb(217 164 65 / 0.1)` |  |
| `overlay` | `rgb(8 7 6 / 0.92)` | lightbox backdrop, sticky header |
| `scrim` | `rgb(0 0 0 / 0.6)` | behind the mobile drawer |
| `danger` | `#e5846f` | 7.4:1 on canvas |
| `success` | `#86c795` | 10.0:1 on canvas |
| `warning` | `#f2a65a` | 9.8:1 on canvas |

Not in the kit: `role-owner`, `role-admin`, `role-staff`, `role-ten-k`, `series-spx`, `series-btc`, `series-re`, `series-k401`. The admin's team badges and the 10K journal's charts keep them.

## Type roles

A type role sets the font, size, weight, spacing and case. Add a color class (except eyebrow and label, which carry
their own) and nothing else typographic.

| Role | Font | Size | What it is for |
|---|---|---|---|
| `type-display` | Cormorant Garamond, uppercase | 40px to 92px | The page's one big headline, its h1. Uppercase serif that scales from 40px on a phone to 92px. |
| `type-title` | Cormorant Garamond, uppercase | 28px to 48px | Section titles (h2). Uppercase serif. Wrap the words to stress in <em> and they turn gold. |
| `type-subtitle` | Cormorant Garamond, uppercase | 22px | Card and product titles (h3). Uppercase serif, 22px. |
| `type-lede` | Poppins | 16px to 18px | The paragraph under a headline: light sans, a little larger than body text. |
| `type-body` | Poppins | 15px | Body copy: light sans, 15px, generous line height. |
| `type-eyebrow` | JetBrains Mono, uppercase | 12px | The small mono line above a title. Usually inside the eyebrow component, with gold rules either side. |
| `type-label` | JetBrains Mono, uppercase | 11px | Small mono captions and labels in uppercase: stat captions, list numbers, form hints. The smallest text there is (11px). |
| `type-button` | Poppins, uppercase | 12px | Button labels. The button component already has it: don't set it by hand. |
| `type-numeral` | Cormorant Garamond | set it with text-* | Figures in the serif face (stats, step numbers), lined up and evenly spaced. Set its size with text-*. |

## Surfaces and ornaments

| Class | What it is for |
|---|---|
| `text-metallic` | The brand's metallic gold text. For the gold words in a title, the wordmark, big numbers. Never with a text shadow. |
| `text-metallic-sheen` | Metallic text that catches the light once as the page loads. Only for the one line that deserves it, at most once a page. |
| `engraving-rosette` | The engraved guilloché medallion behind a hero or the closing call to action. Decorative: aria-hidden, pointer-events-none, -z-10 inside an isolate parent, opacity 5 to 8%. |
| `engraving-field` | The engraved lathe-cut field, like a certificate, behind a statement panel. Same rules as the rosette. |
| `surface-panel` | The default card background: a near-black gradient. Pair it with border border-line and rounded-card. |
| `surface-warm` | A warmer panel with a gold glow at the top, for calls to action, statements and urgency. |
| `surface-gold` | The gold fill. Only the primary button uses it: a gold fill is what a button looks like, so don't fill anything else. |
| `diamond` | The brand's diamond. Size it with size-*: diamond size-2. |
| `rule-gold` | A hairline fading in from transparent to gold. Give it a width (w-10); mirror it with -scale-x-100. |
| `surface-paper` | The founder letter's black stationery. Only for a letter from the founder. |
| `seal` | The gold wax seal that closes the founder letter. Only with surface-paper. |

## Radii, letter-spacing, shadows and widths

| Class | Value | Notes |
|---|---|---|
| `rounded-control` | `2px` |  |
| `rounded-card` | `4px` |  |
| `rounded-shot` | `6px` |  |
| `tracking-tight` | `0.02em` | sentence-case serif, stats |
| `tracking-display` | `0.055em` | uppercase display + section titles |
| `tracking-title` | `0.14em` | card / product titles |
| `tracking-wide` | `0.2em` | names, small caps labels |
| `tracking-button` | `0.24em` | button labels |
| `tracking-label` | `0.3em` | mono eyebrows |
| `shadow-glow` | `0 14px 34px -16px rgb(217 164 65 / 0.7)` |  |
| `shadow-glow-lg` | `0 20px 50px -18px rgb(217 164 65 / 0.85)` |  |
| `shadow-lift` | `0 26px 50px -26px rgb(217 164 65 / 0.4)` |  |
| `shadow-drop` | `0 40px 80px -30px rgb(0 0 0 / 0.95)` |  |
| `shadow-pop` | `0 18px 40px -12px rgb(0 0 0 / 0.85), 0 2px 8px rgb(0 0 0 / 0.45)` |  |
| `max-w-site` | `75rem` | 1200 — header, hero, card grids |
| `max-w-wide` | `70rem` | 1120 — market pages |
| `max-w-main` | `61.25rem` | 980 — most panels + grids |
| `max-w-narrow` | `51.25rem` | 820 — FAQ, statements |
| `max-w-prose` | `40rem` | 640 — paragraphs |

Spacing (padding, margins, gaps) is Tailwind's scale, 4px a step: `p-4` is 16px, `gap-8` is 32px. Pages are
`mx-auto` in a `max-w-wide` column with `px-4` (`sm:px-6`); sections follow each other with `mt-18` or `mt-19`.

## Components

The website's components, exactly as it renders them. Copy the markup and change the words. Where a component shows
several variants, pick one.

### Buttons

Primary (gold, one main action per section), secondary (outlined, the quieter choice), outline and hero, in three heights. A link that looks like a button is an <a>; a form control is a <button>. Keep the arrow icon on the main call to action.

```html
<div class="grid gap-10">
    <div class="grid gap-4">
      <p class="type-label">primary</p>
      <div class="flex flex-wrap items-center gap-4">
        <a class="group relative isolate inline-flex items-center justify-center gap-3 rounded-control type-button text-center transition duration-300 ease-lux hover:-translate-y-0.5 active:translate-y-0 disabled:pointer-events-none disabled:opacity-50 surface-gold text-on-gold font-semibold shadow-glow hover:shadow-glow-lg hover:brightness-110 min-h-10 px-5 py-2.5" href="#"><span>Register free</span></a>        <a class="group relative isolate inline-flex items-center justify-center gap-3 rounded-control type-button text-center transition duration-300 ease-lux hover:-translate-y-0.5 active:translate-y-0 disabled:pointer-events-none disabled:opacity-50 surface-gold text-on-gold font-semibold shadow-glow hover:shadow-glow-lg hover:brightness-110 min-h-12 px-7 py-3.5" href="#"><span>Register free</span><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4 shrink-0 transition-transform duration-300 ease-lux group-hover:translate-x-1"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg></a>        <a class="group relative isolate inline-flex items-center justify-center gap-3 rounded-control type-button text-center transition duration-300 ease-lux hover:-translate-y-0.5 active:translate-y-0 disabled:pointer-events-none disabled:opacity-50 surface-gold text-on-gold font-semibold shadow-glow hover:shadow-glow-lg hover:brightness-110 min-h-14 px-10 py-4" href="#"><span>Register free</span><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4 shrink-0 transition-transform duration-300 ease-lux group-hover:translate-x-1"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg></a>        <button disabled="disabled" class="group relative isolate inline-flex items-center justify-center gap-3 rounded-control type-button text-center transition duration-300 ease-lux hover:-translate-y-0.5 active:translate-y-0 disabled:pointer-events-none disabled:opacity-50 surface-gold text-on-gold font-semibold shadow-glow hover:shadow-glow-lg hover:brightness-110 min-h-12 px-7 py-3.5" type="button"><span>Disabled</span></button>      </div>
    </div>
    <div class="grid gap-4">
      <p class="type-label">secondary</p>
      <div class="flex flex-wrap items-center gap-4">
        <a class="group relative isolate inline-flex items-center justify-center gap-3 rounded-control type-button text-center transition duration-300 ease-lux hover:-translate-y-0.5 active:translate-y-0 disabled:pointer-events-none disabled:opacity-50 border border-line-strong text-fg hover:border-fg-subtle hover:bg-line-hairline min-h-10 px-5 py-2.5" href="#"><span>Back to Black Gold</span></a>        <a class="group relative isolate inline-flex items-center justify-center gap-3 rounded-control type-button text-center transition duration-300 ease-lux hover:-translate-y-0.5 active:translate-y-0 disabled:pointer-events-none disabled:opacity-50 border border-line-strong text-fg hover:border-fg-subtle hover:bg-line-hairline min-h-12 px-7 py-3.5" href="#"><span>Back to Black Gold</span><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4 shrink-0 transition-transform duration-300 ease-lux group-hover:translate-x-1"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg></a>        <a class="group relative isolate inline-flex items-center justify-center gap-3 rounded-control type-button text-center transition duration-300 ease-lux hover:-translate-y-0.5 active:translate-y-0 disabled:pointer-events-none disabled:opacity-50 border border-line-strong text-fg hover:border-fg-subtle hover:bg-line-hairline min-h-14 px-10 py-4" href="#"><span>Back to Black Gold</span><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4 shrink-0 transition-transform duration-300 ease-lux group-hover:translate-x-1"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg></a>        <button disabled="disabled" class="group relative isolate inline-flex items-center justify-center gap-3 rounded-control type-button text-center transition duration-300 ease-lux hover:-translate-y-0.5 active:translate-y-0 disabled:pointer-events-none disabled:opacity-50 border border-line-strong text-fg hover:border-fg-subtle hover:bg-line-hairline min-h-12 px-7 py-3.5" type="button"><span>Disabled</span></button>      </div>
    </div>
    <div class="grid gap-4">
      <p class="type-label">outline</p>
      <div class="flex flex-wrap items-center gap-4">
        <a class="group relative isolate inline-flex items-center justify-center gap-3 rounded-control type-button text-center transition duration-300 ease-lux hover:-translate-y-0.5 active:translate-y-0 disabled:pointer-events-none disabled:opacity-50 border border-line-gold text-gold-bright hover:border-gold hover:bg-gold hover:text-on-gold min-h-10 px-5 py-2.5" href="#"><span>Enter</span></a>        <a class="group relative isolate inline-flex items-center justify-center gap-3 rounded-control type-button text-center transition duration-300 ease-lux hover:-translate-y-0.5 active:translate-y-0 disabled:pointer-events-none disabled:opacity-50 border border-line-gold text-gold-bright hover:border-gold hover:bg-gold hover:text-on-gold min-h-12 px-7 py-3.5" href="#"><span>Enter</span><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4 shrink-0 transition-transform duration-300 ease-lux group-hover:translate-x-1"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg></a>        <a class="group relative isolate inline-flex items-center justify-center gap-3 rounded-control type-button text-center transition duration-300 ease-lux hover:-translate-y-0.5 active:translate-y-0 disabled:pointer-events-none disabled:opacity-50 border border-line-gold text-gold-bright hover:border-gold hover:bg-gold hover:text-on-gold min-h-14 px-10 py-4" href="#"><span>Enter</span><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4 shrink-0 transition-transform duration-300 ease-lux group-hover:translate-x-1"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg></a>        <button disabled="disabled" class="group relative isolate inline-flex items-center justify-center gap-3 rounded-control type-button text-center transition duration-300 ease-lux hover:-translate-y-0.5 active:translate-y-0 disabled:pointer-events-none disabled:opacity-50 border border-line-gold text-gold-bright hover:border-gold hover:bg-gold hover:text-on-gold min-h-12 px-7 py-3.5" type="button"><span>Disabled</span></button>      </div>
    </div>
    <div class="grid gap-4">
      <p class="type-label">hero</p>
      <div class="flex flex-wrap items-center gap-4">
        <a class="group relative isolate inline-flex items-center justify-center gap-3 rounded-control type-button text-center transition duration-300 ease-lux hover:-translate-y-0.5 active:translate-y-0 disabled:pointer-events-none disabled:opacity-50 surface-gold text-on-gold font-semibold shadow-glow hover:shadow-glow-lg hover:brightness-110 animate-throb hover:[animation-play-state:paused] after:absolute after:inset-0 after:-z-10 after:rounded-[inherit] after:shadow-glow-lg after:animate-halo after:content-[&#39;&#39;] hover:after:[animation-play-state:paused] min-h-10 px-5 py-2.5" href="#"><span>Apply to join</span></a>        <a class="group relative isolate inline-flex items-center justify-center gap-3 rounded-control type-button text-center transition duration-300 ease-lux hover:-translate-y-0.5 active:translate-y-0 disabled:pointer-events-none disabled:opacity-50 surface-gold text-on-gold font-semibold shadow-glow hover:shadow-glow-lg hover:brightness-110 animate-throb hover:[animation-play-state:paused] after:absolute after:inset-0 after:-z-10 after:rounded-[inherit] after:shadow-glow-lg after:animate-halo after:content-[&#39;&#39;] hover:after:[animation-play-state:paused] min-h-12 px-7 py-3.5" href="#"><span>Apply to join</span><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4 shrink-0 transition-transform duration-300 ease-lux group-hover:translate-x-1"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg></a>        <a class="group relative isolate inline-flex items-center justify-center gap-3 rounded-control type-button text-center transition duration-300 ease-lux hover:-translate-y-0.5 active:translate-y-0 disabled:pointer-events-none disabled:opacity-50 surface-gold text-on-gold font-semibold shadow-glow hover:shadow-glow-lg hover:brightness-110 animate-throb hover:[animation-play-state:paused] after:absolute after:inset-0 after:-z-10 after:rounded-[inherit] after:shadow-glow-lg after:animate-halo after:content-[&#39;&#39;] hover:after:[animation-play-state:paused] min-h-14 px-10 py-4" href="#"><span>Apply to join</span><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4 shrink-0 transition-transform duration-300 ease-lux group-hover:translate-x-1"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg></a>        <button disabled="disabled" class="group relative isolate inline-flex items-center justify-center gap-3 rounded-control type-button text-center transition duration-300 ease-lux hover:-translate-y-0.5 active:translate-y-0 disabled:pointer-events-none disabled:opacity-50 surface-gold text-on-gold font-semibold shadow-glow hover:shadow-glow-lg hover:brightness-110 animate-throb hover:[animation-play-state:paused] after:absolute after:inset-0 after:-z-10 after:rounded-[inherit] after:shadow-glow-lg after:animate-halo after:content-[&#39;&#39;] hover:after:[animation-play-state:paused] min-h-12 px-7 py-3.5" type="button"><span>Disabled</span></button>      </div>
    </div>
  <div class="grid gap-4">
    <p class="type-label">External link</p>
    <div><a class="group relative isolate inline-flex items-center justify-center gap-3 rounded-control type-button text-center transition duration-300 ease-lux hover:-translate-y-0.5 active:translate-y-0 disabled:pointer-events-none disabled:opacity-50 border border-line-gold text-gold-bright hover:border-gold hover:bg-gold hover:text-on-gold min-h-12 px-7 py-3.5" href="#" target="_blank" rel="noopener"><span>Read all our reviews on Trustpilot</span><span class="sr-only">(opens in a new tab)</span><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4 shrink-0 transition-transform duration-300 ease-lux group-hover:translate-x-0.5 group-hover:-translate-y-0.5"><path d="M7 7h10v10"></path><path d="M7 17 17 7"></path></svg></a></div>
  </div>
</div>
```

### Eyebrow

The small line above a title, with gold rules either side.

```html
<p class="flex items-center type-eyebrow gap-4 justify-center text-center"><span class="rule-gold w-10 shrink-0" aria-hidden="true"></span><span class="inline-flex flex-wrap items-center justify-center gap-x-3 gap-y-1"><span>Why Black Gold</span></span><span class="rule-gold w-10 shrink-0 -scale-x-100" aria-hidden="true"></span></p>
```

### Eyebrow with diamonds

For a note under buttons ("Free · No card needed") or a quieter eyebrow.

```html
<p class="flex items-center type-eyebrow gap-3 justify-center text-center"><span class="diamond size-1.5" aria-hidden="true"></span><span class="inline-flex flex-wrap items-center justify-center gap-x-3 gap-y-1"><span>Two ways in</span></span><span class="diamond size-1.5" aria-hidden="true"></span></p>
```

### Eyebrow in segments

Several words in a row, with diamonds between them.

```html
<p class="flex items-center type-eyebrow gap-4 justify-center text-center"><span class="rule-gold w-10 shrink-0" aria-hidden="true"></span><span class="inline-flex flex-wrap items-center justify-center gap-x-3 gap-y-1"><span>Generate</span><span class="diamond size-1.5" aria-hidden="true"></span><span>Automate</span><span class="diamond size-1.5" aria-hidden="true"></span><span>Dominate</span></span><span class="rule-gold w-10 shrink-0 -scale-x-100" aria-hidden="true"></span></p>
```

### Eyebrow, left aligned

Over left-aligned text.

```html
<p class="flex items-center type-eyebrow gap-4 justify-start"><span class="rule-gold w-10 shrink-0" aria-hidden="true"></span><span class="inline-flex flex-wrap items-center justify-center gap-x-3 gap-y-1"><span>The team behind the trades</span></span></p>
```

### Section heading

Opens every section: eyebrow, title (an <em> in it turns gold), the diamond divider and a short lede. The title is an h2; give it an id the section points to with aria-labelledby.

```html
<header class="flex flex-col gap-5 items-center text-center">
    <p class="flex items-center type-eyebrow gap-4 justify-center text-center"><span class="rule-gold w-10 shrink-0" aria-hidden="true"></span><span class="inline-flex flex-wrap items-center justify-center gap-x-3 gap-y-1"><span>From the Black Gold community</span></span><span class="rule-gold w-10 shrink-0 -scale-x-100" aria-hidden="true"></span></p>  <h2 class="type-title text-fg [&amp;_em]:not-italic [&amp;_em]:text-metallic [&amp;_em]:[box-decoration-break:clone] [&amp;_em]:[-webkit-box-decoration-break:clone]">Real members. <em>Real results.</em></h2>
    <div class="flex items-center gap-3 justify-center" aria-hidden="true"><span class="rule-gold w-18"></span><span class="diamond size-2"></span><span class="rule-gold w-18 -scale-x-100"></span></div>    <p class="type-lede max-w-prose text-fg-soft">Unfiltered wins posted by our members inside the community, every single day.</p>
</header>
```

### Section heading, left aligned

Beside an image or in a two-column layout.

```html
<header class="flex flex-col gap-5 items-start text-left">
    <p class="flex items-center type-eyebrow gap-4 justify-start"><span class="rule-gold w-10 shrink-0" aria-hidden="true"></span><span class="inline-flex flex-wrap items-center justify-center gap-x-3 gap-y-1"><span>What we trade</span></span></p>  <h2 class="type-title text-fg [&amp;_em]:not-italic [&amp;_em]:text-metallic [&amp;_em]:[box-decoration-break:clone] [&amp;_em]:[-webkit-box-decoration-break:clone]">Product <em>suite</em></h2>
    <p class="type-lede max-w-prose text-fg-soft">Four strategies, one terminal.</p>
</header>
```

### Divider

A gold rule with a diamond, between a title and what follows.

```html
<div class="flex items-center gap-3 justify-center" aria-hidden="true"><span class="rule-gold w-18"></span><span class="diamond size-2"></span><span class="rule-gold w-18 -scale-x-100"></span></div>
```

### Brand mark

The Black Gold wordmark in a header or footer. Never redraw it in another font or color.

```html
<a class="inline-flex items-center gap-3" href="#" aria-label="Black Gold — home"><span class="diamond size-2.5" aria-hidden="true"></span><span class="font-display font-normal uppercase leading-none tracking-title text-metallic text-xl">Black Gold</span></a>
```

### Brand mark, stacked

Centered at the top of a page with no header.

```html
<span class="inline-flex items-center flex-col gap-2.5"><span class="diamond size-2.5" aria-hidden="true"></span><span class="font-display font-normal uppercase leading-none tracking-title text-metallic text-2xl">Black Gold</span></span>
```

### Panels

Cards and boxes: the default panel, the warm one with a gold border for emphasis, the inset well, and the one that lifts when it is a link.

```html
<div class="grid gap-6 md:grid-cols-2">
    <div class="relative rounded-card surface-panel border border-line p-6 sm:p-8">
      <p class="type-label mb-3 text-gold">panel · default border</p>
      <p class="type-body text-fg-soft">Black Gold was never built to be a “trading thing.” Trading is a very small part of what we do.</p>
</div>    <div class="relative rounded-card surface-warm border border-line-gold p-6 sm:p-8">
      <p class="type-label mb-3 text-gold">warm · gold border</p>
      <p class="type-body text-fg-soft">Black Gold was never built to be a “trading thing.” Trading is a very small part of what we do.</p>
</div>    <div class="relative rounded-card bg-inset border border-line p-6 sm:p-8">
      <p class="type-label mb-3 text-gold">inset</p>
      <p class="type-body text-fg-soft">Black Gold was never built to be a “trading thing.” Trading is a very small part of what we do.</p>
</div>    <div class="relative rounded-card surface-panel border border-line p-6 sm:p-8 transition duration-300 ease-lux hover:-translate-y-1 hover:border-line-gold hover:shadow-lift">
      <p class="type-label mb-3 text-gold">panel · interactive (hover me)</p>
      <p class="type-body text-fg-soft">Black Gold was never built to be a “trading thing.” Trading is a very small part of what we do.</p>
</div></div>
```

### Stat

One figure with its caption and where it comes from. A performance figure (a win rate, a return) always carries its source and date, and a disclaimer near it.

```html
<div class="relative rounded-card surface-panel border border-line p-6 sm:p-8 flex flex-col items-center gap-3 text-center"><span class="type-numeral text-metallic text-5xl">91.3%</span><span class="type-label text-fg-soft">Win rate</span><span class="text-[0.8125rem] leading-relaxed text-fg-subtle">Closed Power Plays, as of September 2026</span></div>
```

### Check list

Who it is for. Each line starts with a gold check.

```html
<ul class="grid gap-4"><li class="flex items-start gap-3.5 type-body text-fg-soft"><span class="mt-0.5 grid size-6 shrink-0 place-items-center rounded-full border border-line-gold text-gold-bright" aria-hidden="true"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="size-3.5"><path d="M20 6 9 17l-5-5"></path></svg></span><span>Ready to trade with confidence instead of hope and prayer</span></li><li class="flex items-start gap-3.5 type-body text-fg-soft"><span class="mt-0.5 grid size-6 shrink-0 place-items-center rounded-full border border-line-gold text-gold-bright" aria-hidden="true"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="size-3.5"><path d="M20 6 9 17l-5-5"></path></svg></span><span>Looking for a simple, repeatable system that actually works</span></li></ul>
```

### Check list, no

Who it is not for, beside the yes list.

```html
<ul class="grid gap-4"><li class="flex items-start gap-3.5 type-body text-fg-soft"><span class="mt-0.5 grid size-6 shrink-0 place-items-center rounded-full border border-line-strong text-fg-subtle" aria-hidden="true"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="size-3.5"><path d="M18 6 6 18"></path><path d="m6 6 12 12"></path></svg></span><span>Want to day-trade all day long</span></li><li class="flex items-start gap-3.5 type-body text-fg-soft"><span class="mt-0.5 grid size-6 shrink-0 place-items-center rounded-full border border-line-strong text-fg-subtle" aria-hidden="true"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="size-3.5"><path d="M18 6 6 18"></path><path d="m6 6 12 12"></path></svg></span><span>Believe trading should be complicated to be profitable</span></li></ul>
```

### Diamond list

A plain list of points.

```html
<ul class="grid gap-3.5"><li class="flex items-start gap-4 type-body text-fg-soft"><span class="diamond size-2 mt-2.5" aria-hidden="true"></span><span>Access to Exclusive Facebook Group</span></li><li class="flex items-start gap-4 type-body text-fg-soft"><span class="diamond size-2 mt-2.5" aria-hidden="true"></span><span>Daily Live Sessions for 3 days</span></li><li class="flex items-start gap-4 type-body text-fg-soft"><span class="diamond size-2 mt-2.5" aria-hidden="true"></span><span>Complete Session Recordings for calls you miss</span></li><li class="flex items-start gap-4 type-body text-fg-soft"><span class="diamond size-2 mt-2.5" aria-hidden="true"></span><span>One-Trade Setup Training</span></li></ul>
```

### Diamond list, in cards

Points that each deserve a card.

```html
<ul class="grid gap-4 md:grid-cols-2"><li class="flex items-start gap-4 type-body text-fg-soft rounded-card border border-line surface-panel p-6 transition duration-300 ease-lux hover:-translate-y-0.5 hover:border-line-gold"><span class="diamond size-2 mt-2.5" aria-hidden="true"></span><span>We have different tools for different market conditions and seasons.</span></li><li class="flex items-start gap-4 type-body text-fg-soft rounded-card border border-line surface-panel p-6 transition duration-300 ease-lux hover:-translate-y-0.5 hover:border-line-gold"><span class="diamond size-2 mt-2.5" aria-hidden="true"></span><span>Our community has up to <strong>15 live calls a week</strong> for support, setup, topics, training and accountability.</span></li><li class="flex items-start gap-4 type-body text-fg-soft rounded-card border border-line surface-panel p-6 transition duration-300 ease-lux hover:-translate-y-0.5 hover:border-line-gold"><span class="diamond size-2 mt-2.5" aria-hidden="true"></span><span>We are a multi faceted ecosystem that believes in putting the right tools into the right hands at the right <strong>time</strong>.</span></li><li class="flex items-start gap-4 type-body text-fg-soft rounded-card border border-line surface-panel p-6 transition duration-300 ease-lux hover:-translate-y-0.5 hover:border-line-gold"><span class="diamond size-2 mt-2.5" aria-hidden="true"></span><span>We teach how to become profitable and consistent while mitigating risk.</span></li></ul>
```

### Numbered list

Steps or reasons in order, with metallic numerals.

```html
<ol class="grid gap-5 text-left"><li class="flex items-start gap-5 rounded-card border border-line surface-panel p-6 text-[1.0625rem] leading-relaxed text-fg transition duration-300 ease-lux hover:-translate-y-0.5 hover:border-line-gold sm:p-7"><span class="type-numeral text-metallic -mt-1 w-7 shrink-0 text-[2.625rem]" aria-hidden="true">1</span><span><strong>15 minutes a week</strong> is all it took to be profitable.</span></li><li class="flex items-start gap-5 rounded-card border border-line surface-panel p-6 text-[1.0625rem] leading-relaxed text-fg transition duration-300 ease-lux hover:-translate-y-0.5 hover:border-line-gold sm:p-7"><span class="type-numeral text-metallic -mt-1 w-7 shrink-0 text-[2.625rem]" aria-hidden="true">2</span><span>You didn’t have to stare at a screen or “chart.”</span></li></ol>
```

### Feature cards

What's included: numbered cards with an icon each. Three across on a computer, two on a tablet, one on a phone; a short last row centers.

```html
<ol class="flex flex-wrap justify-center gap-5 text-left"><li class="flex basis-full flex-col gap-5 rounded-card border border-line surface-panel p-6 transition duration-300 ease-lux hover:-translate-y-0.5 hover:border-line-gold sm:p-7 sm:basis-[calc((100%-1.25rem)/2)] lg:basis-[calc((100%-2.5rem)/3)]"><div class="flex items-center justify-between" aria-hidden="true"><span class="grid size-12 place-items-center rounded-control border border-line-gold bg-inset text-gold-bright"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="size-5"><rect width="7" height="7" x="3" y="3" rx="1"></rect><rect width="7" height="7" x="14" y="3" rx="1"></rect><rect width="7" height="7" x="14" y="14" rx="1"></rect><rect width="7" height="7" x="3" y="14" rx="1"></rect></svg></span><span class="type-label text-gold">01</span></div><p class="type-body text-fg-soft [&amp;_strong]:font-medium [&amp;_strong]:text-fg"><strong>16 pre-curated equity portfolios</strong> to choose from</p></li><li class="flex basis-full flex-col gap-5 rounded-card border border-line surface-panel p-6 transition duration-300 ease-lux hover:-translate-y-0.5 hover:border-line-gold sm:p-7 sm:basis-[calc((100%-1.25rem)/2)] lg:basis-[calc((100%-2.5rem)/3)]"><div class="flex items-center justify-between" aria-hidden="true"><span class="grid size-12 place-items-center rounded-control border border-line-gold bg-inset text-gold-bright"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="size-5"><path d="M12 8V4H8"></path><rect width="16" height="12" x="4" y="8" rx="2"></rect><path d="M2 14h2"></path><path d="M20 14h2"></path><path d="M15 13v2"></path><path d="M9 13v2"></path></svg></span><span class="type-label text-gold">02</span></div><p class="type-body text-fg-soft [&amp;_strong]:font-medium [&amp;_strong]:text-fg">Fully passive and automated</p></li><li class="flex basis-full flex-col gap-5 rounded-card border border-line surface-panel p-6 transition duration-300 ease-lux hover:-translate-y-0.5 hover:border-line-gold sm:p-7 sm:basis-[calc((100%-1.25rem)/2)] lg:basis-[calc((100%-2.5rem)/3)]"><div class="flex items-center justify-between" aria-hidden="true"><span class="grid size-12 place-items-center rounded-control border border-line-gold bg-inset text-gold-bright"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="size-5"><path d="M8 2v4"></path><path d="M16 2v4"></path><rect width="18" height="18" x="3" y="4" rx="2"></rect><path d="M3 10h18"></path><path d="m14 14-4 4"></path><path d="m10 14 4 4"></path></svg></span><span class="type-label text-gold">03</span></div><p class="type-body text-fg-soft [&amp;_strong]:font-medium [&amp;_strong]:text-fg">Cancel any time</p></li><li class="flex basis-full flex-col gap-5 rounded-card border border-line surface-panel p-6 transition duration-300 ease-lux hover:-translate-y-0.5 hover:border-line-gold sm:p-7 sm:basis-[calc((100%-1.25rem)/2)] lg:basis-[calc((100%-2.5rem)/3)]"><div class="flex items-center justify-between" aria-hidden="true"><span class="grid size-12 place-items-center rounded-control border border-line-gold bg-inset text-gold-bright"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="size-5"><path d="M21 12c.552 0 1.005-.449.95-.998a10 10 0 0 0-8.953-8.951c-.55-.055-.998.398-.998.95v8a1 1 0 0 0 1 1z"></path><path d="M21.21 15.89A10 10 0 1 1 8 2.83"></path></svg></span><span class="type-label text-gold">04</span></div><p class="type-body text-fg-soft [&amp;_strong]:font-medium [&amp;_strong]:text-fg">All major sectors and industries covered</p></li><li class="flex basis-full flex-col gap-5 rounded-card border border-line surface-panel p-6 transition duration-300 ease-lux hover:-translate-y-0.5 hover:border-line-gold sm:p-7 sm:basis-[calc((100%-1.25rem)/2)] lg:basis-[calc((100%-2.5rem)/3)]"><div class="flex items-center justify-between" aria-hidden="true"><span class="grid size-12 place-items-center rounded-control border border-line-gold bg-inset text-gold-bright"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="size-5"><path d="M12 6v6l4 2"></path><circle cx="12" cy="12" r="10"></circle></svg></span><span class="type-label text-gold">05</span></div><p class="type-body text-fg-soft [&amp;_strong]:font-medium [&amp;_strong]:text-fg">A seamless process for busy individuals who can’t trade all the time</p></li></ol>
```

### Questions and answers

Frequently asked questions. Plain HTML <details>, so it opens and closes with no script; one opens at a time because they share a name.

```html
<div class="grid gap-3">
    <details name="accordion-1" class="group rounded-card border border-line surface-panel transition-colors duration-300 open:border-line-gold">
      <summary class="flex cursor-pointer list-none items-center gap-5 rounded-card px-5 py-5 sm:px-6 [&::-webkit-details-marker]:hidden">
          <span class="type-label text-gold" aria-hidden="true">01</span>
        <span class="flex-1 text-[0.9375rem] font-normal leading-snug text-fg transition-colors group-open:text-gold-bright">Do I need trading experience?</span>
        <span class="relative size-3.5 shrink-0" aria-hidden="true">
          <span class="absolute inset-x-0 top-1/2 h-px -translate-y-1/2 bg-gold"></span>
          <span class="absolute inset-y-0 left-1/2 w-px -translate-x-1/2 bg-gold transition duration-300 ease-lux group-open:rotate-90 group-open:opacity-0"></span>
        </span>
      </summary>
      <div class="type-body px-5 pb-6 text-fg-soft sm:px-6 sm:pl-15">
        No. The challenge is built for newer traders as much as experienced ones.
      </div>
    </details>
    <details name="accordion-1" class="group rounded-card border border-line surface-panel transition-colors duration-300 open:border-line-gold">
      <summary class="flex cursor-pointer list-none items-center gap-5 rounded-card px-5 py-5 sm:px-6 [&::-webkit-details-marker]:hidden">
          <span class="type-label text-gold" aria-hidden="true">02</span>
        <span class="flex-1 text-[0.9375rem] font-normal leading-snug text-fg transition-colors group-open:text-gold-bright">What if I can&#39;t make a live session?</span>
        <span class="relative size-3.5 shrink-0" aria-hidden="true">
          <span class="absolute inset-x-0 top-1/2 h-px -translate-y-1/2 bg-gold"></span>
          <span class="absolute inset-y-0 left-1/2 w-px -translate-x-1/2 bg-gold transition duration-300 ease-lux group-open:rotate-90 group-open:opacity-0"></span>
        </span>
      </summary>
      <div class="type-body px-5 pb-6 text-fg-soft sm:px-6 sm:pl-15">
        Every session is recorded, so you can catch up on the replay.
      </div>
    </details>
    <details name="accordion-1" class="group rounded-card border border-line surface-panel transition-colors duration-300 open:border-line-gold">
      <summary class="flex cursor-pointer list-none items-center gap-5 rounded-card px-5 py-5 sm:px-6 [&::-webkit-details-marker]:hidden">
          <span class="type-label text-gold" aria-hidden="true">03</span>
        <span class="flex-1 text-[0.9375rem] font-normal leading-snug text-fg transition-colors group-open:text-gold-bright">How much time does it take?</span>
        <span class="relative size-3.5 shrink-0" aria-hidden="true">
          <span class="absolute inset-x-0 top-1/2 h-px -translate-y-1/2 bg-gold"></span>
          <span class="absolute inset-y-0 left-1/2 w-px -translate-x-1/2 bg-gold transition duration-300 ease-lux group-open:rotate-90 group-open:opacity-0"></span>
        </span>
      </summary>
      <div class="type-body px-5 pb-6 text-fg-soft sm:px-6 sm:pl-15">
        Most days you&#39;ll be done trading by 9 AM ET.
      </div>
    </details>
</div>
```

## Sections

Whole sections, built from the components, in the order a funnel page usually takes. `template.html` puts them
together into one page.

### Hero

the page's opening. The engraved medallion behind it, the brand mark, an eyebrow, the page's one h1 (type-display; the words in <em> turn gold), a lede, the main call to action and a note under it. The hero button's glow pulses past its edges, so it sits in a wrapper that clips sideways (overflow-x-clip): without one, a phone scrolls sideways while it pulses.

```html
<section aria-labelledby="hero-title" class="relative isolate flex flex-col items-center gap-7 pt-11 pb-6 text-center sm:pt-16">
  <div aria-hidden="true" class="engraving-rosette pointer-events-none absolute top-[46%] left-1/2 -z-10 aspect-square w-[min(66rem,165vw)] -translate-1/2 opacity-[0.07]"></div>
  <span class="inline-flex items-center flex-col gap-2.5"><span class="diamond size-2.5" aria-hidden="true"></span><span class="font-display font-normal uppercase leading-none tracking-title text-metallic text-2xl">Black Gold</span></span>
  <p class="flex items-center type-eyebrow gap-4 justify-center text-center"><span class="rule-gold w-10 shrink-0" aria-hidden="true"></span><span class="inline-flex flex-wrap items-center justify-center gap-x-3 gap-y-1"><span>Free live training</span></span><span class="rule-gold w-10 shrink-0 -scale-x-100" aria-hidden="true"></span></p>
  <h1 id="hero-title" class="type-display text-fg [&amp;_em]:not-italic [&amp;_em]:text-metallic [&amp;_em]:[box-decoration-break:clone] [&amp;_em]:[-webkit-box-decoration-break:clone]">The 3 Day <em>E.A.T.</em> Challenge</h1>
  <div class="flex items-center gap-3 justify-center" aria-hidden="true"><span class="rule-gold w-18"></span><span class="diamond size-2"></span><span class="rule-gold w-18 -scale-x-100"></span></div>
  <p class="type-lede max-w-xl text-fg-soft">Three evenings of live training on Zoom. Register once and you&#39;re in for all three sessions.</p>
  <div class="-mx-4 flex flex-col items-center gap-5 self-stretch overflow-x-clip px-4 py-4">
    <a class="group relative isolate inline-flex items-center justify-center gap-3 rounded-control type-button text-center transition duration-300 ease-lux hover:-translate-y-0.5 active:translate-y-0 disabled:pointer-events-none disabled:opacity-50 surface-gold text-on-gold font-semibold shadow-glow hover:shadow-glow-lg hover:brightness-110 animate-throb hover:[animation-play-state:paused] after:absolute after:inset-0 after:-z-10 after:rounded-[inherit] after:shadow-glow-lg after:animate-halo after:content-[&#39;&#39;] hover:after:[animation-play-state:paused] min-h-14 px-10 py-4" href="#register"><span>Save my free seat</span><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4 shrink-0 transition-transform duration-300 ease-lux group-hover:translate-x-1"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg></a>
    <p class="flex items-center type-eyebrow gap-3 justify-center text-center text-fg-muted"><span class="diamond size-1.5" aria-hidden="true"></span><span class="inline-flex flex-wrap items-center justify-center gap-x-3 gap-y-1"><span>Free · Live on Zoom</span></span><span class="diamond size-1.5" aria-hidden="true"></span></p>
  </div>
</section>
```

### Steps

a section heading and a numbered list, for how something works or reasons in order. Every section is a <section> labelled by its h2's id, spaced from the one before with mt-18 or mt-19.

```html
<section aria-labelledby="steps-title" class="mt-18 flex flex-col items-center gap-8 text-center">
  <header class="flex flex-col gap-5 items-center text-center">
    <p class="flex items-center type-eyebrow gap-4 justify-center text-center"><span class="rule-gold w-10 shrink-0" aria-hidden="true"></span><span class="inline-flex flex-wrap items-center justify-center gap-x-3 gap-y-1"><span>How it works</span></span><span class="rule-gold w-10 shrink-0 -scale-x-100" aria-hidden="true"></span></p>
    <h2 id="steps-title" class="type-title text-fg [&amp;_em]:not-italic [&amp;_em]:text-metallic [&amp;_em]:[box-decoration-break:clone] [&amp;_em]:[-webkit-box-decoration-break:clone]">Three evenings. <em>One plan.</em></h2>
    <div class="flex items-center gap-3 justify-center" aria-hidden="true"><span class="rule-gold w-18"></span><span class="diamond size-2"></span><span class="rule-gold w-18 -scale-x-100"></span></div>
  </header>
  <ol class="grid w-full max-w-main gap-5 text-left"><li class="flex items-start gap-5 rounded-card border border-line surface-panel p-6 text-[1.0625rem] leading-relaxed text-fg transition duration-300 ease-lux hover:-translate-y-0.5 hover:border-line-gold sm:p-7"><span class="type-numeral text-metallic -mt-1 w-7 shrink-0 text-[2.625rem]" aria-hidden="true">1</span><span><strong>Register once</strong> and your join link comes by email and text.</span></li><li class="flex items-start gap-5 rounded-card border border-line surface-panel p-6 text-[1.0625rem] leading-relaxed text-fg transition duration-300 ease-lux hover:-translate-y-0.5 hover:border-line-gold sm:p-7"><span class="type-numeral text-metallic -mt-1 w-7 shrink-0 text-[2.625rem]" aria-hidden="true">2</span><span><strong>Join live</strong> on Zoom, from your phone or your computer.</span></li><li class="flex items-start gap-5 rounded-card border border-line surface-panel p-6 text-[1.0625rem] leading-relaxed text-fg transition duration-300 ease-lux hover:-translate-y-0.5 hover:border-line-gold sm:p-7"><span class="type-numeral text-metallic -mt-1 w-7 shrink-0 text-[2.625rem]" aria-hidden="true">3</span><span><strong>Come back</strong> the next evening: the same link works for all three.</span></li></ol>
</section>
```

### Features

a section heading and feature cards, for what someone gets. Three across on a computer, two on a tablet, one on a phone; a short last row centers. Each card has one Lucide icon and a two-digit number.

```html
<section aria-labelledby="features-title" class="mt-19 flex flex-col gap-8">
  <header class="flex flex-col gap-5 items-center text-center">
    <p class="flex items-center type-eyebrow gap-4 justify-center text-center"><span class="rule-gold w-10 shrink-0" aria-hidden="true"></span><span class="inline-flex flex-wrap items-center justify-center gap-x-3 gap-y-1"><span>What you get</span></span><span class="rule-gold w-10 shrink-0 -scale-x-100" aria-hidden="true"></span></p>
    <h2 id="features-title" class="type-title text-fg [&amp;_em]:not-italic [&amp;_em]:text-metallic [&amp;_em]:[box-decoration-break:clone] [&amp;_em]:[-webkit-box-decoration-break:clone]">Everything in <em>three evenings</em></h2>
    <div class="flex items-center gap-3 justify-center" aria-hidden="true"><span class="rule-gold w-18"></span><span class="diamond size-2"></span><span class="rule-gold w-18 -scale-x-100"></span></div>
  </header>
  <ol class="flex flex-wrap justify-center gap-5 text-left"><li class="flex basis-full flex-col gap-5 rounded-card border border-line surface-panel p-6 transition duration-300 ease-lux hover:-translate-y-0.5 hover:border-line-gold sm:p-7 sm:basis-[calc((100%-1.25rem)/2)] lg:basis-[calc((100%-2.5rem)/3)]"><div class="flex items-center justify-between" aria-hidden="true"><span class="grid size-12 place-items-center rounded-control border border-line-gold bg-inset text-gold-bright"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="size-5"><path d="m16 13 5.223 3.482a.5.5 0 0 0 .777-.416V7.87a.5.5 0 0 0-.752-.432L16 10.5"></path><rect x="2" y="6" width="14" height="12" rx="2"></rect></svg></span><span class="type-label text-gold">01</span></div><p class="type-body text-fg-soft [&amp;_strong]:font-medium [&amp;_strong]:text-fg"><strong>Three live sessions</strong> with the Black Gold team</p></li><li class="flex basis-full flex-col gap-5 rounded-card border border-line surface-panel p-6 transition duration-300 ease-lux hover:-translate-y-0.5 hover:border-line-gold sm:p-7 sm:basis-[calc((100%-1.25rem)/2)] lg:basis-[calc((100%-2.5rem)/3)]"><div class="flex items-center justify-between" aria-hidden="true"><span class="grid size-12 place-items-center rounded-control border border-line-gold bg-inset text-gold-bright"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="size-5"><rect width="14" height="20" x="5" y="2" rx="2" ry="2"></rect><path d="M12 18h.01"></path></svg></span><span class="type-label text-gold">02</span></div><p class="type-body text-fg-soft [&amp;_strong]:font-medium [&amp;_strong]:text-fg">Join from <strong>your phone or your computer</strong></p></li><li class="flex basis-full flex-col gap-5 rounded-card border border-line surface-panel p-6 transition duration-300 ease-lux hover:-translate-y-0.5 hover:border-line-gold sm:p-7 sm:basis-[calc((100%-1.25rem)/2)] lg:basis-[calc((100%-2.5rem)/3)]"><div class="flex items-center justify-between" aria-hidden="true"><span class="grid size-12 place-items-center rounded-control border border-line-gold bg-inset text-gold-bright"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" class="size-5"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"></path><path d="M16 3.128a4 4 0 0 1 0 7.744"></path><path d="M22 21v-2a4 4 0 0 0-3-3.87"></path><circle cx="9" cy="7" r="4"></circle></svg></span><span class="type-label text-gold">03</span></div><p class="type-body text-fg-soft [&amp;_strong]:font-medium [&amp;_strong]:text-fg">Learn beside <strong>traders doing the same</strong></p></li></ol>
</section>
```

### Statement

one sentence that matters, engraved like a certificate in a gold-framed warm panel, with a diamond at the top and bottom. At most one a page.

```html
<div class="mt-18">
  <div class="relative isolate mx-auto max-w-main rounded-card border-2 border-gold surface-warm px-5 py-9 text-center shadow-glow sm:px-12 sm:py-13">
    <div aria-hidden="true" class="engraving-field pointer-events-none absolute inset-0 -z-10 rounded-[inherit] opacity-[0.06]"></div>
    <div aria-hidden="true" class="pointer-events-none absolute inset-2 -z-10 border border-line-gold-subtle sm:inset-2.5"></div>
    <span class="diamond absolute -top-1.75 left-1/2 size-3 -translate-x-1/2" aria-hidden="true"></span>
    <p class="font-display text-[clamp(1.25rem,2.6vw,2.0625rem)] font-medium uppercase leading-snug tracking-[0.045em] text-balance text-fg [&amp;_em]:not-italic [&amp;_em]:text-metallic">This is for people who want a <em>simple, repeatable</em> process, not another screen to stare at all day.</p>
    <span class="diamond absolute -bottom-1.75 left-1/2 size-3 -translate-x-1/2" aria-hidden="true"></span>
  </div>
</div>
```

### Who it's for

two panels side by side (stacked on a phone), a yes list in the warm panel and a no list in the plain one.

```html
<section aria-labelledby="fit-title" class="mt-19 flex flex-col items-center gap-8">
  <header class="flex flex-col gap-5 items-center text-center">
    <p class="flex items-center type-eyebrow gap-4 justify-center text-center"><span class="rule-gold w-10 shrink-0" aria-hidden="true"></span><span class="inline-flex flex-wrap items-center justify-center gap-x-3 gap-y-1"><span>Is it for you?</span></span><span class="rule-gold w-10 shrink-0 -scale-x-100" aria-hidden="true"></span></p>
    <h2 id="fit-title" class="type-title text-fg [&amp;_em]:not-italic [&amp;_em]:text-metallic [&amp;_em]:[box-decoration-break:clone] [&amp;_em]:[-webkit-box-decoration-break:clone]">Who it&#39;s <em>for</em></h2>
    <div class="flex items-center gap-3 justify-center" aria-hidden="true"><span class="rule-gold w-18"></span><span class="diamond size-2"></span><span class="rule-gold w-18 -scale-x-100"></span></div>
  </header>
  <div class="grid w-full max-w-main gap-6 md:grid-cols-2">
    <div class="relative rounded-card surface-warm border border-line-gold p-6 sm:p-8">
      <h3 class="type-subtitle mb-6 text-fg">This is for you if you&#39;re</h3>
      <ul class="grid gap-4"><li class="flex items-start gap-3.5 type-body text-fg-soft"><span class="mt-0.5 grid size-6 shrink-0 place-items-center rounded-full border border-line-gold text-gold-bright" aria-hidden="true"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="size-3.5"><path d="M20 6 9 17l-5-5"></path></svg></span><span>Ready to trade with confidence instead of hope and prayer</span></li><li class="flex items-start gap-3.5 type-body text-fg-soft"><span class="mt-0.5 grid size-6 shrink-0 place-items-center rounded-full border border-line-gold text-gold-bright" aria-hidden="true"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="size-3.5"><path d="M20 6 9 17l-5-5"></path></svg></span><span>Looking for a simple, repeatable system that actually works</span></li></ul>
    </div>
    <div class="relative rounded-card surface-panel border border-line p-6 sm:p-8">
      <h3 class="type-subtitle mb-6 text-fg">It isn&#39;t if you</h3>
      <ul class="grid gap-4"><li class="flex items-start gap-3.5 type-body text-fg-soft"><span class="mt-0.5 grid size-6 shrink-0 place-items-center rounded-full border border-line-strong text-fg-subtle" aria-hidden="true"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="size-3.5"><path d="M18 6 6 18"></path><path d="m6 6 12 12"></path></svg></span><span>Want to day-trade all day long</span></li><li class="flex items-start gap-3.5 type-body text-fg-soft"><span class="mt-0.5 grid size-6 shrink-0 place-items-center rounded-full border border-line-strong text-fg-subtle" aria-hidden="true"><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="size-3.5"><path d="M18 6 6 18"></path><path d="m6 6 12 12"></path></svg></span><span>Believe trading should be complicated to be profitable</span></li></ul>
    </div>
  </div>
</section>
```

### Stats

up to four figures in a row (one a row on a phone). Each says where it comes from. A performance figure (a win rate, a return) also needs a disclaimer next to it and a compliance check before it goes live: don't add new ones.

```html
<section aria-label="The challenge in numbers" class="mt-18">
  <div class="mx-auto grid max-w-main gap-5 sm:grid-cols-3">
    <div class="relative rounded-card surface-panel border border-line p-6 sm:p-8 flex flex-col items-center gap-3 text-center"><span class="type-numeral text-metallic text-5xl">3</span><span class="type-label text-fg-soft">Live sessions</span><span class="text-[0.8125rem] leading-relaxed text-fg-subtle">On Zoom, three evenings in a row</span></div>
    <div class="relative rounded-card surface-panel border border-line p-6 sm:p-8 flex flex-col items-center gap-3 text-center"><span class="type-numeral text-metallic text-5xl">$0</span><span class="type-label text-fg-soft">To join</span><span class="text-[0.8125rem] leading-relaxed text-fg-subtle">One registration for all three</span></div>
    <div class="relative rounded-card surface-panel border border-line p-6 sm:p-8 flex flex-col items-center gap-3 text-center"><span class="type-numeral text-metallic text-5xl">15</span><span class="type-label text-fg-soft">Live calls a week</span><span class="text-[0.8125rem] leading-relaxed text-fg-subtle">At most, for members of the community</span></div>
  </div>
</section>
```

### Register

where the GHL form goes. A warm panel with a gold border holds the heading and the form. Paste GHL's embed code (the iframe and the script from the form's Embed button) in place of the dashed placeholder, and style the form itself in GHL's form builder with the values under "GHL forms". The section's id is what the page's buttons link to (href="#register"); scroll-mt-24 keeps it clear of a sticky header.

```html
<section id="register" aria-labelledby="register-title" class="mt-19 scroll-mt-24">
  <div class="mx-auto flex max-w-narrow flex-col items-center gap-6 rounded-card border border-line-gold surface-warm px-5 py-9 text-center sm:px-10 sm:py-12">
    <p class="flex items-center type-eyebrow gap-3 justify-center text-center"><span class="diamond size-1.5" aria-hidden="true"></span><span class="inline-flex flex-wrap items-center justify-center gap-x-3 gap-y-1"><span>Register free</span></span><span class="diamond size-1.5" aria-hidden="true"></span></p>
    <h2 id="register-title" class="type-title text-fg [&amp;_em]:not-italic [&amp;_em]:text-metallic [&amp;_em]:[box-decoration-break:clone] [&amp;_em]:[-webkit-box-decoration-break:clone]">Save your <em>seat</em></h2>
    <p class="type-body max-w-prose text-fg-soft">Your join link arrives by email and text as soon as you register.</p>
    <div class="grid w-full place-items-center rounded-card border border-dashed border-line-strong bg-inset px-5 py-14">
      <p class="type-label">The GHL form goes here</p>
    </div>
  </div>
</section>
```

### Questions

a section heading and the accordion. Each answer is a <details>; giving them all the same name opens one at a time. Number them 01, 02 …

```html
<section aria-labelledby="faq-title" class="mt-19 flex flex-col gap-8">
  <header class="flex flex-col gap-5 items-center text-center">
    <p class="flex items-center type-eyebrow gap-4 justify-center text-center"><span class="rule-gold w-10 shrink-0" aria-hidden="true"></span><span class="inline-flex flex-wrap items-center justify-center gap-x-3 gap-y-1"><span>Straight answers</span></span><span class="rule-gold w-10 shrink-0 -scale-x-100" aria-hidden="true"></span></p>
    <h2 id="faq-title" class="type-title text-fg [&amp;_em]:not-italic [&amp;_em]:text-metallic [&amp;_em]:[box-decoration-break:clone] [&amp;_em]:[-webkit-box-decoration-break:clone]">Common <em>questions</em></h2>
    <div class="flex items-center gap-3 justify-center" aria-hidden="true"><span class="rule-gold w-18"></span><span class="diamond size-2"></span><span class="rule-gold w-18 -scale-x-100"></span></div>
  </header>
  <div class="mx-auto grid w-full max-w-narrow gap-3">
    <details name="faq" class="group rounded-card border border-line surface-panel transition-colors duration-300 open:border-line-gold">
      <summary class="flex cursor-pointer list-none items-center gap-5 rounded-card px-5 py-5 sm:px-6 [&amp;::-webkit-details-marker]:hidden">
        <span class="type-label text-gold" aria-hidden="true">01</span>
        <span class="flex-1 text-[0.9375rem] font-normal leading-snug text-fg transition-colors group-open:text-gold-bright">Is there a cost?</span>
        <span class="relative size-3.5 shrink-0" aria-hidden="true">
          <span class="absolute inset-x-0 top-1/2 h-px -translate-y-1/2 bg-gold"></span>
          <span class="absolute inset-y-0 left-1/2 w-px -translate-x-1/2 bg-gold transition duration-300 ease-lux group-open:rotate-90 group-open:opacity-0"></span>
        </span>
      </summary>
      <div class="type-body px-5 pb-6 text-fg-soft sm:px-6 sm:pl-15">No. The challenge is free.</div>
    </details>
    <details name="faq" class="group rounded-card border border-line surface-panel transition-colors duration-300 open:border-line-gold">
      <summary class="flex cursor-pointer list-none items-center gap-5 rounded-card px-5 py-5 sm:px-6 [&amp;::-webkit-details-marker]:hidden">
        <span class="type-label text-gold" aria-hidden="true">02</span>
        <span class="flex-1 text-[0.9375rem] font-normal leading-snug text-fg transition-colors group-open:text-gold-bright">Do I need trading experience?</span>
        <span class="relative size-3.5 shrink-0" aria-hidden="true">
          <span class="absolute inset-x-0 top-1/2 h-px -translate-y-1/2 bg-gold"></span>
          <span class="absolute inset-y-0 left-1/2 w-px -translate-x-1/2 bg-gold transition duration-300 ease-lux group-open:rotate-90 group-open:opacity-0"></span>
        </span>
      </summary>
      <div class="type-body px-5 pb-6 text-fg-soft sm:px-6 sm:pl-15">No. It&#39;s built for newer traders as much as experienced ones.</div>
    </details>
    <details name="faq" class="group rounded-card border border-line surface-panel transition-colors duration-300 open:border-line-gold">
      <summary class="flex cursor-pointer list-none items-center gap-5 rounded-card px-5 py-5 sm:px-6 [&amp;::-webkit-details-marker]:hidden">
        <span class="type-label text-gold" aria-hidden="true">03</span>
        <span class="flex-1 text-[0.9375rem] font-normal leading-snug text-fg transition-colors group-open:text-gold-bright">How do I join the sessions?</span>
        <span class="relative size-3.5 shrink-0" aria-hidden="true">
          <span class="absolute inset-x-0 top-1/2 h-px -translate-y-1/2 bg-gold"></span>
          <span class="absolute inset-y-0 left-1/2 w-px -translate-x-1/2 bg-gold transition duration-300 ease-lux group-open:rotate-90 group-open:opacity-0"></span>
        </span>
      </summary>
      <div class="type-body px-5 pb-6 text-fg-soft sm:px-6 sm:pl-15">Your join link comes by email and text when you register. The same link works for all three evenings.</div>
    </details>
  </div>
</section>
```

### Call to action

the page's closing ask. A gold-framed warm panel with the engraved medallion behind its title, a short pitch, the main button (full width on a phone) and a note.

```html
<section aria-labelledby="cta-title" class="relative isolate mt-19 overflow-hidden rounded-card border border-line-gold surface-warm px-5 pt-11 pb-10 text-center sm:px-9 sm:pt-16 sm:pb-14">
  <div aria-hidden="true" class="engraving-rosette pointer-events-none absolute top-[42%] left-1/2 -z-10 aspect-square w-[min(58rem,150vw)] -translate-1/2 opacity-[0.06]"></div>
  <p class="flex items-center type-eyebrow gap-4 justify-center text-center mb-5"><span class="rule-gold w-10 shrink-0" aria-hidden="true"></span><span class="inline-flex flex-wrap items-center justify-center gap-x-3 gap-y-1"><span>Three evenings, free</span></span><span class="rule-gold w-10 shrink-0 -scale-x-100" aria-hidden="true"></span></p>
  <h2 id="cta-title" class="type-title text-[clamp(2rem,5vw,3.875rem)] leading-[1.05] text-fg [&amp;_em]:not-italic [&amp;_em]:text-metallic">Your seat is <em>waiting</em></h2>
  <p class="type-lede mx-auto mt-5 max-w-[38.75rem] text-fg-soft">Register once, join live from anywhere, and leave with a plan you can follow.</p>
  <div class="mt-8 flex flex-col items-stretch justify-center gap-4 sm:flex-row sm:flex-wrap sm:items-center">
    <a class="group relative isolate inline-flex items-center justify-center gap-3 rounded-control type-button text-center transition duration-300 ease-lux hover:-translate-y-0.5 active:translate-y-0 disabled:pointer-events-none disabled:opacity-50 surface-gold text-on-gold font-semibold shadow-glow hover:shadow-glow-lg hover:brightness-110 min-h-14 px-10 py-4 w-full sm:w-auto sm:min-w-72" href="#register"><span>Save my free seat</span><svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4 shrink-0 transition-transform duration-300 ease-lux group-hover:translate-x-1"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg></a>
  </div>
  <p class="flex items-center type-eyebrow gap-3 justify-center text-center mt-5 text-fg-muted"><span class="diamond size-1.5" aria-hidden="true"></span><span class="inline-flex flex-wrap items-center justify-center gap-x-3 gap-y-1"><span>Free · Live on Zoom</span></span><span class="diamond size-1.5" aria-hidden="true"></span></p>
</section>
```

### Footer

after </main>, on every page. The brand mark, the legal links (they live on the website), and the website's disclosures word for word: when the website's footer changes, its wording wins, so copy it from there. Keep the copyright line exactly as it is (it was worded for GHL's SMS approval) and update its year.

```html
<footer class="mt-24 border-t border-line-gold-subtle bg-inset">
  <div class="mx-auto max-w-site px-4 py-16 sm:px-6 lg:px-8">
    <div class="flex flex-col gap-10 md:flex-row md:items-start md:justify-between">
      <div class="flex flex-col items-start gap-5">
        <a class="inline-flex items-center gap-3" href="https://blackgoldtrading.ai/" aria-label="Black Gold — home"><span class="diamond size-2.5" aria-hidden="true"></span><span class="font-display font-normal uppercase leading-none tracking-title text-metallic text-2xl">Black Gold</span></a>
        <p class="max-w-xs text-sm leading-relaxed text-fg-subtle">An entire fully contained ecosystem for entrepreneurs pursuing financial freedom.</p>
      </div>
      <nav aria-labelledby="footer-legal">
        <h2 id="footer-legal" class="type-label mb-4 text-gold">Legal</h2>
        <ul class="grid gap-3">
          <li><a href="https://blackgoldtrading.ai/privacy" class="text-sm text-fg-soft transition-colors duration-300 hover:text-gold-bright">Privacy Policy</a></li>
          <li><a href="https://blackgoldtrading.ai/terms" class="text-sm text-fg-soft transition-colors duration-300 hover:text-gold-bright">Terms of Service</a></li>
          <li><a href="https://blackgoldtrading.ai/refund" class="text-sm text-fg-soft transition-colors duration-300 hover:text-gold-bright">Refund Policy</a></li>
          <li><a href="https://blackgoldtrading.ai/contact" class="text-sm text-fg-soft transition-colors duration-300 hover:text-gold-bright">Contact Us</a></li>
        </ul>
      </nav>
    </div>
    <div class="mt-14 grid gap-4 border-t border-line-hairline pt-10">
      <p class="max-w-4xl text-xs leading-relaxed text-fg-muted">Trading futures, forex, options, equities and event contracts involves substantial risk of loss and is not suitable for every investor. You could lose all or more than your initial investment. Only use risk capital. Past performance is not necessarily indicative of future results. Black Gold Trading provides education and tools. Nothing on this site is personalized investment, tax or legal advice.</p>
      <p class="max-w-4xl text-xs leading-relaxed text-fg-muted">Individual results may vary. Many traders lose money. Trading involves substantial risk and is not suitable for all investors. These testimonials represent individual experiences and do not guarantee similar results.</p>
      <p class="max-w-4xl text-xs leading-relaxed text-fg-muted">This site is not part of the Facebook or Instagram websites or Meta Platforms, Inc., and is not endorsed by Meta in any way. FACEBOOK and INSTAGRAM are trademarks of Meta Platforms, Inc.</p>
    </div>
    <div class="mt-10 flex flex-col gap-3 border-t border-line-hairline pt-8 sm:flex-row sm:items-center sm:justify-between">
      <p class="text-xs text-fg-muted">© 2026 TKRE LLC. Black Gold Trading is a brand of TKRE LLC.</p>
      <p class="type-label inline-flex items-center gap-3">Black Gold <span class="diamond size-1.5" aria-hidden="true"></span> Private Members Ecosystem</p>
    </div>
  </div>
</footer>
```

## Icons

Lucide 0.562.0. Paste the `<svg>` and size it with the `class` (`size-4` beside text, `size-5` in a feature card);
it takes the text color of its parent. Decorative icons keep `aria-hidden="true"`. Any other Lucide icon works the
same way, drawn with these attributes.

```html
<!-- arrow-right -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg>
<!-- arrow-left -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="m12 19-7-7 7-7"></path><path d="M19 12H5"></path></svg>
<!-- check -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M20 6 9 17l-5-5"></path></svg>
<!-- x -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M18 6 6 18"></path><path d="m6 6 12 12"></path></svg>
<!-- chevron-down -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="m6 9 6 6 6-6"></path></svg>
<!-- chevron-right -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="m9 18 6-6-6-6"></path></svg>
<!-- circle-check -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><circle cx="12" cy="12" r="10"></circle><path d="m9 12 2 2 4-4"></path></svg>
<!-- circle-alert -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><circle cx="12" cy="12" r="10"></circle><line x1="12" x2="12" y1="8" y2="12"></line><line x1="12" x2="12.01" y1="16" y2="16"></line></svg>
<!-- info -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><circle cx="12" cy="12" r="10"></circle><path d="M12 16v-4"></path><path d="M12 8h.01"></path></svg>
<!-- calendar-days -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M8 2v4"></path><path d="M16 2v4"></path><rect width="18" height="18" x="3" y="4" rx="2"></rect><path d="M3 10h18"></path><path d="M8 14h.01"></path><path d="M12 14h.01"></path><path d="M16 14h.01"></path><path d="M8 18h.01"></path><path d="M12 18h.01"></path><path d="M16 18h.01"></path></svg>
<!-- clock -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M12 6v6l4 2"></path><circle cx="12" cy="12" r="10"></circle></svg>
<!-- video -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="m16 13 5.223 3.482a.5.5 0 0 0 .777-.416V7.87a.5.5 0 0 0-.752-.432L16 10.5"></path><rect x="2" y="6" width="14" height="12" rx="2"></rect></svg>
<!-- play -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M5 5a2 2 0 0 1 3.008-1.728l11.997 6.998a2 2 0 0 1 .003 3.458l-12 7A2 2 0 0 1 5 19z"></path></svg>
<!-- users -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"></path><path d="M16 3.128a4 4 0 0 1 0 7.744"></path><path d="M22 21v-2a4 4 0 0 0-3-3.87"></path><circle cx="9" cy="7" r="4"></circle></svg>
<!-- user -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"></path><circle cx="12" cy="7" r="4"></circle></svg>
<!-- mail -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="m22 7-8.991 5.727a2 2 0 0 1-2.009 0L2 7"></path><rect x="2" y="4" width="20" height="16" rx="2"></rect></svg>
<!-- message-circle -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M2.992 16.342a2 2 0 0 1 .094 1.167l-1.065 3.29a1 1 0 0 0 1.236 1.168l3.413-.998a2 2 0 0 1 1.099.092 10 10 0 1 0-4.777-4.719"></path></svg>
<!-- smartphone -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><rect width="14" height="20" x="5" y="2" rx="2" ry="2"></rect><path d="M12 18h.01"></path></svg>
<!-- monitor -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><rect width="20" height="14" x="2" y="3" rx="2"></rect><line x1="8" x2="16" y1="21" y2="21"></line><line x1="12" x2="12" y1="17" y2="21"></line></svg>
<!-- map-pin -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"></path><circle cx="12" cy="10" r="3"></circle></svg>
<!-- star -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679a2.123 2.123 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.123 2.123 0 0 0-.611 1.878l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.122 2.122 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.122 2.122 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.122 2.122 0 0 0 1.597-1.16z"></path></svg>
<!-- shield-check -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"></path><path d="m9 12 2 2 4-4"></path></svg>
<!-- lock -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><rect width="18" height="11" x="3" y="11" rx="2" ry="2"></rect><path d="M7 11V7a5 5 0 0 1 10 0v4"></path></svg>
<!-- gift -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><rect x="3" y="8" width="18" height="4" rx="1"></rect><path d="M12 8v13"></path><path d="M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7"></path><path d="M7.5 8a2.5 2.5 0 0 1 0-5A4.8 8 0 0 1 12 8a4.8 8 0 0 1 4.5-5 2.5 2.5 0 0 1 0 5"></path></svg>
<!-- trophy -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M10 14.66v1.626a2 2 0 0 1-.976 1.696A5 5 0 0 0 7 21.978"></path><path d="M14 14.66v1.626a2 2 0 0 0 .976 1.696A5 5 0 0 1 17 21.978"></path><path d="M18 9h1.5a1 1 0 0 0 0-5H18"></path><path d="M4 22h16"></path><path d="M6 9a6 6 0 0 0 12 0V3a1 1 0 0 0-1-1H7a1 1 0 0 0-1 1z"></path><path d="M6 9H4.5a1 1 0 0 1 0-5H6"></path></svg>
<!-- target -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><circle cx="12" cy="12" r="10"></circle><circle cx="12" cy="12" r="6"></circle><circle cx="12" cy="12" r="2"></circle></svg>
<!-- zap -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M4 14a1 1 0 0 1-.78-1.63l9.9-10.2a.5.5 0 0 1 .86.46l-1.92 6.02A1 1 0 0 0 13 10h7a1 1 0 0 1 .78 1.63l-9.9 10.2a.5.5 0 0 1-.86-.46l1.92-6.02A1 1 0 0 0 11 14z"></path></svg>
<!-- trending-up -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M16 7h6v6"></path><path d="m22 7-8.5 8.5-5-5L2 17"></path></svg>
<!-- chart-candlestick -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M9 5v4"></path><rect width="4" height="6" x="7" y="9" rx="1"></rect><path d="M9 15v2"></path><path d="M17 3v2"></path><rect width="4" height="8" x="15" y="5" rx="1"></rect><path d="M17 13v3"></path><path d="M3 3v16a2 2 0 0 0 2 2h16"></path></svg>
<!-- graduation-cap -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z"></path><path d="M22 10v6"></path><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"></path></svg>
<!-- book-open -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M12 7v14"></path><path d="M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z"></path></svg>
<!-- sparkles -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M11.017 2.814a1 1 0 0 1 1.966 0l1.051 5.558a2 2 0 0 0 1.594 1.594l5.558 1.051a1 1 0 0 1 0 1.966l-5.558 1.051a2 2 0 0 0-1.594 1.594l-1.051 5.558a1 1 0 0 1-1.966 0l-1.051-5.558a2 2 0 0 0-1.594-1.594l-5.558-1.051a1 1 0 0 1 0-1.966l5.558-1.051a2 2 0 0 0 1.594-1.594z"></path><path d="M20 2v4"></path><path d="M22 4h-4"></path><circle cx="4" cy="20" r="2"></circle></svg>
<!-- external-link -->
<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="size-4"><path d="M15 3h6v6"></path><path d="M10 14 21 3"></path><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"></path></svg>
```

## GHL forms

A GHL form embed is GHL's own page in a frame, so bgt.css can't reach it. Set these in GHL's form builder (Styles) so
the form matches the page:

| Setting | Value | From the design system |
|---|---|---|
| Form background | Transparent | The panel behind it shows through |
| Field background | `#070707` | inset |
| Field border | `rgb(255 255 255 / 0.2)` | line-strong, 1px |
| Field border, focused | `#d9a441` | gold |
| Field text | `#f3ead8`, Poppins 300, 15px | fg |
| Placeholder | `#8d877c` | fg-muted |
| Labels | `#bdb4a3`, JetBrains Mono 11px, uppercase, letter-spacing 0.2em | type-label |
| Errors | `#e5846f` | danger |
| Button | `#d9a441` background, `#0b0a08` text, Poppins 500 12px, uppercase | the primary button |
| Corners | `2px` | rounded-control, fields and button |

## Before you hand it over

- `python3 scripts/check_page.py page.html` reports no errors.
- At 320 and 390 pixels wide nothing scrolls sideways, no text is cut off, and every button is easy to tap.
- One `<h1>`; each section has its `<h2>`; the words in `<em>` are the ones that matter.
- Every class is in `classes.txt`; no `style` attributes; no colors or fonts typed in.
- The footer and its disclosures are there, word for word from the website.
- `bgt.css` is the latest: its stamp says 1.0.3.

## Changing the design system

The kit is generated from the website's design system, so it can't fall behind it. If a page needs something the kit
doesn't have (a color, a section, a component), don't add it to the page: suggest it through Slack's Issues list
("Report an Issue"), with a screenshot or a sample page that shows it. A change the tech team takes on goes into the
design system itself, is checked against the website, and then reaches the website and the next version of this kit
at once.

The newest kit is always at https://github.com/Black-Gold-Trading/bgt-design-kit. When its version is newer than this file's, download it and upload it in place
of this one, in whichever assistant you use.

Made from Black-Gold-Trading/bgt-web's design system at 100cc66, as the platform holds it.
