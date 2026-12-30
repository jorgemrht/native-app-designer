# Before drawing, and again before showing

The one list read whole for any drawing. The scripts find what can be measured (contrast, cut or overlapping text, targets, alignment,
a sheet with no way out, a missing state): their findings explain themselves, and `guide.py check <id>` says more. This is what only a
person sees. Read it before drawing; then, with the pictures open, go down it once more and correct what is there.

## Contents
- What a generated design looks like
- The shape of the screen
- Actions
- What the system draws
- States and words
- Another platform's habits
- What is a component
- Looking at the pictures

## What a generated design looks like

- **Equal boxes.** A grid of icon, heading and text; cards inside cards; a big figure with four tiles and a sparkline for any
  product. Lead with this product's own content, and vary the surfaces.
- **The row that says nothing.** The same symbol in every row, a grey line, a pill at the right, and half the screen empty. Two to six
  things the person knows by name are large objects with their own state; many alike are a real native list where the difference leads.
- **Ornament.** Small capitals over headings, `01 / 02 / 03`, gradient text, a coloured stripe down a card's edge, glows, grain,
  emoji for icons, monospace to look technical, rings and pills that say nothing. None of these.
- **The default colours** (white, grey, the system's blue; a lone purple) offered as the design. The accent marks what is acted on, once a
  screen. Secondary text on a tinted surface takes that surface's hue, not dead grey.
- **Everything the same weight.** One focal point, two or three things after it, the rest quiet. More space above a heading than
  below it. Elevation declared once: a tone, a border or a shadow.
- **A familiar layout, broken.** An inbox, a playlist, a calendar or a checkout keeps the arrangement people know; the product's idea goes
  beside it.

## The shape of the screen

- The platform's own bars, sidebars, inspectors and controls, never hand-made ones, never recoloured. Glass is for bars and floating
  controls; content uses surfaces.
- Tabs go to places and never act. About three groups in a bar and one primary action; a title under fifteen characters.
- One leading line for all that is stacked: heading, cards and, inside them, drawing, name and button. Two cards side by side share
  a height and their buttons share a line. Line up what the eye sees, not the box.
- A small card with a full-width button has everything **centred** over it: drawing, name, detail. A card that is a row keeps the leading edge.
- **Concentric corners**: the inner radius is the outer one minus the gap between them. A capsule near a card's corner needs a card round
  enough: half the capsule's height plus the gap.
- **A list beside its detail is a split view**: the person hides the list, brings it back and drags its edge, and the content can take the
  whole screen. On iPad draw landscape, portrait, list hidden and a narrow window; on Mac, shown and hidden. What must always be at hand is in
  the detail's bar, never only in the list's.
- On iPhone and iPad, grouped canvas with borderless cards and rows; on Android, tonal surfaces with no outline.
- A row holds a title, one line and one value. A hostname, an amount or a code is never what gets cut.
- Four choices at most at one decision. What is needed to decide is on the same screen, not remembered from another.
- Nothing under a floating bar, the home indicator or the keyboard. On a foldable, nothing across the hinge.

## Actions

- One primary action. In a form or a short step it is at the **bottom, right above the keyboard**, not floating halfway up nor in a top corner;
  a creation `+` belongs in the bar on Apple platforms and is a floating button on Android.
- A sheet's only bar button, its ✕, is at the **trailing** edge. The same action is not in the bar and at the bottom.
- What destroys takes the destructive role, sits apart from its neighbours and says how it is confirmed or undone. On Apple platforms
  **one irreversible action is an alert** with Cancel, never a balloon; a confirmation dialog only chooses between two or more. The usual, undoable
  thing is done at once with undo and no alert. Sign out lives at the end of Settings.
- Things that are on or off as a whole are **tiles that are the control**: they look on or off, say «On» or «Off», and carry a small round
  button at the top trailing corner. No small switch in a card's corner. Long lists of settings keep the system's switch.
- What a swipe, a long press or a drag does is also in a button or a menu.
- On iOS 27 bar buttons are symbols with an accessibility label; Edit and Select stay in words. A status goes in the subtitle or the content.

## What the system draws

- **Alerts, dialogs, menus, notifications, the Home Screen, share sheets, pickers, sign-in and purchase**: the kit's piece untouched. Yours are
  only the title, the message, the buttons and their roles. Look at each in light **and** in dark.
- **Scanning a code**: the live image fills the screen, the bars float on it, one line of help, the system's highlight on the code. No box,
  grid, brackets or shutter. What the camera sees is drawn like a photo.
- **A Home Screen widget on Apple platforms**: the system's ground, state by symbol and word, few targets, its button 34 pt (28 when small)
  inside the 16 pt margins. Not the app's list copied, nor a phone button.
- **A code the product shows** is large, dark on a white tile with its margin; the page it opens is designed too.
- An empty, error or unavailable screen on Apple platforms is `ContentUnavailableView`: bare symbol, title, line, one button.

## States and words

- Every state that can happen on that device, and none that cannot (a Mac does not scan). The `full` state's bottom button is not left on an
  error or a loading screen. Selection circles, handles and batch bars exist only while editing.
- Empty says what belongs here and offers the action that fills it. The error sits by its cause and says what happened and what to do.
  Show what is known while the rest loads. Closing with changes asks first.
- Design the worst case: the longest name, no value, zero, a hundred, the largest text.
- Buttons are verbs that name the result; no «OK», «Yes» or «No» for a decision. One word per thing. No blame, codes or «oops».
  Whole sentences, translated. No invented people, prices or reviews passed off as real. A field keeps its label while typing.

## Another platform's habits

- On Android: no iOS tab bar, chevrons, action sheets or iOS switches. On iPhone: no floating action button, drawer, snackbar or filter-chip
  strip. On the Mac: denser controls, the toolbar and the menu bar, not large touch rows. From the web: no hover-only actions,
  underlined links as buttons, hamburger or breadcrumbs.
- A larger window shows more at once; it is never a stretched phone. Decide by size class, not by device or orientation.

## What is a component

One purpose, said without «and»; its structure is, or could be, on more screens with other data, even if one has it today; the platform does not
have it whole (a `Toggle` row, a menu's option, an alert are the system's; a container you fill, as `ContentUnavailableView`, makes a component);
what varies is a parameter. It is the whole piece, not a fragment of it. Look for the piece inside what repeats, a row, a badge, a tile, never a
stretch of a screen. The same thing in a list and a sidebar is one component. Name it for what it tells or does, not for its screen or its shape.

## Looking at the pictures

1. In two seconds: what is seen first, and is it what the person opened the app for?
2. Which element is the most ordinary? It is nearly always a list, a card or an icon. Improve that one.
3. Which screen seems to be from another app? Look at the widget, the error, the empty state and the smallest platform.
4. Is light as considered as dark? Do two states still differ in grey?
5. Name the three weakest things, correct them, and look again.
