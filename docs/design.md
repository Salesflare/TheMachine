# Design

One design system for the dashboard, the hosted app and the website. Its tokens sit between `design-tokens:start` and
`design-tokens:end` at the top of the dashboard's stylesheet (`dashboard/base-tokens.css`); the hosted service carries the identical block, and a test there
keeps the two equal. Change a token in both places at once, and set it only there (a language's or theme's own value aside): a second
plain `:root` value makes the shared one a line that never applies here, and the website still needs it.

The model is the calm, editorial feel of Claude's apps and sites, in our own colors, with our mascot and logo. What
makes that feel is mostly restraint: warm neutral paper, ink text, one accent used rarely, hairlines instead of shadows,
and a serif that only speaks at the top of the hierarchy.

## What we take from Claude's design

Observed on claude.ai, claude.com and anthropic.com (public pages, light and dark, 390px and 1280px):

- **Paper and ink.** A warm off-white page (`#FAF9F5`), pure white cards on it, and a slightly darker "sunken" tone
  for tracks and quiet fills. Text is near-black ink, with two greys for secondary and tertiary text. Dark mode is the
  same idea inverted: a warm near-black page, cards one step lighter, ivory text. No gradients, no tinted borders.
- **The accent is rare.** Claude's clay orange appears in the logo and on one or two actions; everything else is
  neutral. The main call to action is often plain ink (near-black in light, ivory in dark).
- **Serif for voice, sans for interface.** Display and page headings are a serif at a light-to-regular weight (330 to
  500), normal letter-spacing, generous size. Everything you operate (buttons, tabs, labels, card titles, menus) is a
  sans at 400 or 500. No bold serif, no italics for emphasis, no uppercase tracking for labels except the tiniest.
- **A small, tight type scale.** 12, 13.5, 15 (body), 17, 20, 26, and a large display size. Body line-height about 1.5;
  headings 1.1 to 1.25.
- **Hairlines, not boxes.** Cards are a 1px line at about 10% ink and a large radius (12 to 16px), with at most a
  barely visible shadow in light mode and none in dark. Lists inside a card are rows divided by a line.
- **Buttons.** 8px radius, 500 weight, about 36 to 40px tall. Primary is filled; secondary is a white (dark: lifted)
  fill with a hairline; tertiary is text only with a soft fill on hover.
- **Segmented controls.** A sunken track with the current option raised on it. Chips and filter pills are fully round,
  sunken fill, small sans text.
- **Inputs.** White (dark: sunken) fill, hairline border, 8 to 10px radius; focus darkens the border and adds a soft ring.
- **Menus and dialogs.** Raised surface, hairline, 12 to 16px radius, one soft shadow. The only place shadows are strong.
- **Hover and focus.** Hover changes the fill a little, never the border color or size; focus is a visible ring.
- **Motion.** Short (about 150ms) and eased out; nothing bounces.
- **Density and alignment.** Content sits in one reading column, left aligned, with consistent 8px-based gaps; air
  comes from the spacing between groups, not from big paddings inside them.
- **Icons.** Thin, rounded line icons (about 1.5 to 1.75px stroke) at 16 to 20px, in the text color.

## Our translation

| Role | Light | Dark | Token |
| --- | --- | --- | --- |
| Page | warm paper `#F8F7F3` | warm charcoal `#1B1C1F` | `--c-bg` |
| Card | white | `#232428` | `--c-surface` |
| Lifted (secondary buttons, popovers in dark) | `#FFFFFF` | `#2C2D32` | `--c-raised` |
| Sunken (tracks, chips, code, quiet fills) | `#EFEDE6` | `#151619` | `--c-sunken` |
| Line / strong line | ink at 10% / 18% | white at 9% / 17% | `--c-line`, `--c-line-strong` |
| Text / secondary / tertiary | `#1D1D1B` / `#5A5954` / `#75736D` | `#F3F0E8` / `#C4C1B8` / `#94918A` | `--c-text`, `--c-text-2`, `--c-text-3` |
| Accent (mint) | `#4E6B34` | `#BCCBA8` | `--c-accent` |
| Accent tint (current tab, selected) | mint at 15% on white | a greener mint at 17% on the card | `--c-accent-tint` |
| Attention (amber), warning (orange), Network (lavender) | `#8A5C00`, `#B0561A`, `#5E4F86` | `#FFD76B`, `#ECA45B`, `#C7B5E2` | `--c-amber`, `--c-orange`, `--c-lavender` |

- **An error, or a button that deletes for good, is orange** (`--orange`; words on an orange button `--charcoal`), what
  went well mint. There is no red token; recording alone is red, in both themes. A token nothing defines fails
  `tests/test_css_tokens.py`: its fallback color would follow no theme.
- **Mint is our clay.** One filled mint button per card or page (the thing to do), the live dot, the current tab's
  tint, focus rings. Not headings, not links, not hero text.
- **Cream warms the dark text** (`#F3F0E8`) instead of coloring headings. Headings are ink in both themes.
- **Typefaces.** Source Serif 4 (with its optical sizes, so display sizes get the fine display cut) for the display
  line, page titles, section heads and dialog titles, at weight 380 to 460. Inter for everything else at 400 and 500,
  600 only for card titles and numbers. Both are bundled under the SIL Open Font License, in their Latin letters; Inter
  also in Cyrillic, loaded only by a page that shows it (Russian headings use the device's serif).
- **The mascot and logo** stay as they are: the mascot beside the title in the dashboard, on empty states and in the
  website's hero; the wordmark in the website's header.
- **The wash.** Behind every page sits a still wash of the palette: sage (as Organizations), dusty lavender (People)
  and soft gold (Projects), large, soft and off-center, fixed and never moving. Its strength is one token per theme
  and screen, a phone's a little under a computer's (`--wash-k` in `dashboard/base-look.css`), next to its colors,
  the cards' shadow and the bars' translucency. Cards stay opaque on it with a soft shadow, in dark too, where
  their surface and edge lines are a touch lighter so they stand clear of it. The desktop app's box
  (`desktop/ui/style.css`) has the same wash, colors and strength in two corners, sage at the top and lavender at the
  bottom, with its grain and a thin light line along the top. It is slightly see-through: its surface at 76% over the
  system's blur of what is behind it (in dark its secondary and quiet text a touch lighter, so a bright window behind
  keeps them at 3:1 and up), on macOS (a blur view with the box's round corners, inside the room for its
  shadow) and on Windows 11 22H2 and later (the system's acrylic, with its own shadow and 8 px round corners, so that
  window has no room around it). It is solid on Windows 10, on Linux, which has no blur to ask for, and with Reduce
  transparency or Transparency effects off. A state at work there has a small olive dot that pulses gently, still with
  reduced motion.
- **Blur and focus.** Besides the desktop box (above), only the bars are translucent and blur what scrolls under them:
  the phone's top bar, a chat's header and Calendar's header once it sticks, edge to edge, with one shared tint and
  blur (`--chrome`, `--blur`). Bars at the bottom (a chat's message box, Talk's bar) sit right on the wash. With reduced
  transparency the bars turn solid and the blur goes; the wash stays, as it is a still background. The picked to-do has a thin olive line and a soft glow; keyboard focus adds a
  solid mint ring. `?look=current`, `glass-soft`, `glass` or `glass-earth` show earlier tries for now
  (`dashboard/base-looks.css`, kept on the device); `?look=default` goes back.
- **At rest.** Hidden, behind another window or untouched for two minutes, the page stands still (`data-rest` on the
  root, `dashboard/shell-tabs.js`): each step of an endless animation has the whole window drawn again, on a phone too.
  Write `var(--endless)` where an animation would say `infinite`, a pulse in `steps(8)`, and start a script's own motion or stop it on the
  `rest` event. Spinners, a recording's dot and the game go on. `tests/test_idle_page_dashboard.mjs` holds it to a few
  frames a second.
- **The holidays.** From December 14 until January 4, 2:00 on the device's own clock (`HOLIDAYS` in
  `dashboard/shell-core.js`), the wash keeps its lavender and strength with pine for sage and candle gold for gold, the
  mascot wears a Santa cap, a few small, slow flakes fall across the screen behind the cards and chips (none with reduced
  motion, still while the page is at rest), and the greeting says Happy holidays. `?look=holiday` shows it
  any day. Settings, General, This device, **Holiday look** turns it off there. The rest is
  `dashboard/base-holiday.css` and `.js`.
- **Omarchy theme.** On a Machine that runs on Omarchy, the dashboard follows the Omarchy theme (Settings, General, This
  device): on by default in a browser on that computer itself, off on other devices until picked, and an explicit off
  is kept. `machine/omarchy.py` reads the current theme's `colors.toml` (only `#rrggbb` values pass) and
  `paintOmarchy` in dashboard.html maps it onto the tokens above: page `background`, cards a 5% foreground mix (dark)
  or 60% white (light), text `foreground` with 78% and 60% mixes, accent `accent`, amber `yellow`, orange `orange`,
  links `blue`, lavender `magenta`. The theme's `mode` sets light or dark. `dashboard/base-omarchy.css` swaps the few
  fixed colors (the page glow, toasts) for tokens. While on and in view the page asks every 2 s with the last ETag
  (the theme files' change times): a 304 from a stat until the theme changes, so a switch shows within seconds. The
  dashboard has no push channel; status refreshes are polls too.

## Components

- **Naming**: what people see is a **to-do** ("to-dos" in running text, "To-dos" as a heading, "New to-do" on
  buttons). "Card" stays the code name (`suggestions`, `card_id`, `.card`, `/api/cards`) and the name of the visual
  component in these docs.
- **Layout**: every tab, and Settings, uses the same reading column: `--measure` (720px) plus 24px gutters, so `main`
  is 768px. No tab sets its own width, and the page keeps the scrollbar's room (`scrollbar-gutter: stable`), so a
  short tab like Calendar doesn't shift or look narrower than a long one.
- **Phone header bars** (the top bar, a to-do's chat): the buttons at either end are 44px boxes whose glyphs sit on the
  content's gutters (☰ and + on the cards' edges, ‹ and ⋯ on the chat's text and bubbles), every glyph on the title's
  cap-height center line, and a long title ends in an ellipsis before the right button. Every page starts the same
  space below the top bar as its side padding (`--page-top` in `dashboard/shell-sidebar.css`), so no title sits right
  under the bar; Calendar's sticky header reaches up to the bar and keeps its title at that same line.
- **Room for a finger**: a control that looks smaller than 44px (Snooze, Mark done and ⋮ in a conversation's head, the
  Inbox's pills, the Calendar's ‹ › and views) keeps its look and takes a tap over 44px of height on a touch screen,
  never wider (`dashboard/shell-touch.css`). Mark done stands 14px clear of its neighbors.
- **Rows, measured**: words and icons sit in the middle of their row or button (a `display:flex` row needs
  `align-items:center`), rows of one menu are equally far apart and 44px high on a phone (`--menu-row`), a menu stays
  clear of the screen's edge, and a word of its button's. `tests/test_spacing_dashboard.mjs` measures it on the shared
  menus and pickers; a new one joins with a line there.
- **Text that steps back** (a past meeting) takes the tertiary text color, never an opacity: it stays readable.
- **Sidebar**: one component for every width. From 1024px it is a column on the left: the tabs as quiet rows with
  icons (To-dos, Calendar, Graph, Fleet, Learning, Connections), Search (opens the palette, to-dos first), the to-dos by section (Done folded), and Browser, Help, Settings and the status at the bottom, which stay in view while the rest scrolls (a window under 640px high scrolls as one column, as the drawer does); it folds
  to icons (Ctrl/⌘+B). Graph has its own rows, People, Organizations and Projects, each a colored square and a count,
  under a fold that is remembered; a row opens that pane and the address keeps it (`#graph=orgs`). Below 1024px the
  same sidebar is a drawer under a slim top bar with a menu button: a swipe from the left edge or All to-dos in a chat
  also opens it, and ✕, the shade, Esc, back or a swipe to the left closes it, as does picking a row. On a phone, the
  search icon in the top bar (on every page) opens the palette: one field, "Search or ask" (the sidebar's row says the same), with to-dos,
  the Graph, commands and a Messages group (the top matches from everything read, plus See all results, which opens the
  Messages results page; that page has no sidebar row) together. Each page has a serif title in the column, except To-dos: there the tagline is
  a quiet serif line at body size, muted, with the counts under it, so the to-dos lead; a phone starts at the first
  section head, which carries the counts, and keeps only the all-clear line.
- **Boards** (Graph › Projects): Board is the default, List / Board in the header, remembered per device. Columns are
  the stages, with "Stalled or declined" as a row underneath; chips switch boards. A tile: logo, name, next step, why
  it last moved with the date (opens the message), and a no-reply chip from 10 days. Eight tiles a column, then
  "Show N more". Drag a tile, or use its ⋯ menu. Under 900px the columns scroll sideways and snap; on a phone one
  stage at a time with stage tabs, and the board is picked from a menu.
  A suggested board is one calm box above it ("Start a board for Hiring?", its stages as a flow, Save, Edit, Not now),
  not a card. The editor is a dialog, a bottom sheet on a phone, with Save kept in reach at its foot; a removed stage
  says where its projects go, and Delete asks once more.
- **Long lists**: one loader for every list, a page at a time from the Machine. In the sidebar and the drawer, Done
  opens on its 10 latest and the other groups on 8; a quiet **Show more** adds 20 (fetching older done to-dos when
  needed), folding starts over, and the counts stay whole. In the main pane (Done, People, Organizations, Projects) the
  next 30 load as you near the end, with a subtle loading row and **Show more** as the fallback; going back from an
  item keeps the pages and the scroll. A Graph page has tabs that filter, each with its count (an empty tab is not
  shown): People All, Gone quiet, New this week; Organizations All, Warm up; Projects Open, Done. A quiet menu at their
  right sets the order (Closest, Last contact, Name A–Z; for Projects Last activity, Name A–Z, Stage), kept per page on
  the device. The Graph search waits for a short pause in typing (Enter and Find are at once); emptying it brings the
  list back as it was, at once, and a late answer to an older search never shows. The chevron next to Graph darkens on
  hover inside the row's own highlight, with no box of its own. The browser tab's title follows the page. The command palette lists done to-dos in a Done group under the open ones, also those not loaded yet.
- **Calendar**: the next seven days, read-only. An agenda by day (Overdue, Today, Tomorrow, then each weekday), one
  row per item: the time (or Due, All day), a tone dot (a ring for a meeting, amber due, orange overdue, lavender coming
  back or a check-in, mint a promise), the title and one quiet line. A meeting's to-do shows as a chip (in the line on a
  phone). On a computer a Week toggle shows seven columns instead; the choice is kept on the device.
- **Sub-tabs** (Fleet, Graph, Learning, Connections): a row of round pills under the tabs, the current one tinted, with a count
  (orange when something needs you). One row at every width: it scrolls and fades where it doesn't fit. Each pane is drawn at once and
  shown one at a time; the choice is kept, and links open one (`#graph=roles`). On the Graph the address follows the pane.
- **Section heads**: the serif heading and its count as a small pill on one line, a one-line explainer below.
- **To-dos' head**: every fact once. One block, the robot and its line (serif 17, as large as the section titles, in the
  softer text color; a phone has the robot in its top bar instead) and under it one line of facts at the meta size
  (13.5 on a computer, 12 on a phone): the counters and, last, the check. The check's place always holds one short
  thing: "Checked 10:03", which opens what it read with Check now, the robot's busy line, what a press found, or a
  failed or late check with Check now. The line is 20px high and never wraps: counters that don't fit leave from the
  end, so nothing below moves as the text changes. The robot hangs out to the left, centered on both lines.
- **To-dos' sections** (For you, Just done, the folds) are one family: serif 17, 56px rows with a hairline between, the
  chevron in the gutter, the count on the cards' right edge, For you's button with its time before it.
- **Above the first to-do** everything keeps one left edge, the cards' text edge, with dots, ticks and chevrons in the
  gutter, and only these sizes: 17 for titles, 15 for body, the meta size for the rest. Spacing: 8 within a group, 24
  between groups. This holds for banners and notices, the setup guide, first look, milestone and offer cards too.
- **Notices over the to-dos** (limits, Fixed, Needs you, offline) share one box: 15px text, 10px above and below, the large
  radius. The dot belongs to the first line, as far from the edge as from the words. What a notice offers sits at the
  right while the words keep 16em beside it, else under them on their left edge. A command to run is a field with Copy.
- **Extras over the to-dos** (the digest, the setup steps, a milestone, an offer, an unsent email, resets left, Just done, the first
  look's note, notifications): up to three show as they are. More fold into a row of chips that name them, with an icon
  each (`dashboard/todos-extras.js`): what needs the owner most first (an unsent email, a reset that stopped work,
  notifications, setup), two lines at most (one on a computer when they fit), the rest under All with the number at the
  right end of the last line. One about something that stopped keeps the amber dot. What went wrong or runs (notices, a
  first look, follow-ups going out) never folds. A new extra gets its line in `XR_KINDS`.
- **Cards**: surface, 1px line, 14px radius; a slim tone mark at the top left for urgency; title in sans 600;
  body in secondary text; actions left to right, one primary.
- **Buttons**: primary (mint fill), secondary (lifted fill and hairline), quiet (text; on hover a rounded soft tint with room around the text, its negative margin keeping the layout still). Links styled as buttons match the others: no underline, same height, centered.
  8px radius, 500 weight.
- **Touch**: on a touch screen, pills, small buttons and switches look the same and take a tap over 44px of height, from
  one shared rule (`dashboard/base-controls.css`). It never grows wider, so a neighbor keeps its own. Another small
  button joins by its selector there, unless it has a `::before` of its own.
- **Chips**: round, sunken fill, 12px sans 500, with a 6px dot in the tone color.
- **Inputs**: hairline, 8px radius, mint border and soft ring on focus.
- **Empty states**: the mascot, one short serif line, one muted sentence; no dashed boxes.
- **Eyebrows** (small labels above headings): 12.5px sans 500 in tertiary text, sentence case.
- **Cards in another AI** (`apps/`, [Connect other AIs](ai-connections.md#apps)): the same tokens, chips and buttons
  inside the AI's chat. The AI's own look wins where it sends one: its background, text, line, font and radius
  variables map onto ours (`apps/app.css`), and its light or dark theme sets ours. No card of our own around it: the
  host draws the border. Rows on hairlines: the title (a button with a chevron; it opens the to-do in the card, Back returns to
  the row), then the status chip and meta on one baseline, then the to-do's own main action (primary), Mark done and
  Snooze, beside the title from 560px; a row whose buttons would wrap keeps the main action and More. One primary at
  most; 44px targets on a phone; 16px side padding, every word on that edge; summary and draft at most `--measure`
  wide. Finish in the card; Open in The Machine sits at the end of the action row, the fallback. After a press its
  line says what happened, with Undo beside it. The chip's ground is the text color at 8% over the host's background, so
  it lifts the same in light and dark.

## Checking it

Run the sandbox (`scripts/sandbox.sh shots`) and the hosted service's sandbox, and look at 390px and 1280px in light and
dark. The shots runner fails on anything wider than the screen, overlapping controls and wrapped dates.
