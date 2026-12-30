# Design judgement: from the need to a design people want to use

Correct is the floor. A screen can pass every check and still be one more list with an icon, a name and a button.
This file is how the designer thinks before drawing, what «attractive» means so that it can be checked, how options are
made, and how to criticise your own work. Read it at Discovery, at System, before each screen and at the critique.

## Contents

- Understand it before giving it a form
- What attractive means
- The product's own idea
- Lists, rows and collections
- Components with character
- One product on every screen
- What surrounds the app
- Words
- The critique

## Understand it before giving it a form

Answer these seven in `PRODUCT.md` › Direction, one line each, before any colour or layout. Take them from what the person
said and from the project; ask only for what is missing and changes the design. A line that would serve another app is
not answered yet.

| Question | What it decides |
|---|---|
| **Who, and in which moment?** One real person, where they are, with which hand, how many seconds they have | Size, density, light or dark first, what fits in one glance |
| **What do they open it to find out or to do?** | The first thing on the main screen |
| **What stops them?** The doubt, the fear, the laziness: rarely «I lack the feature» | What to remove, what to say at that point |
| **What do they do today instead?** | What must stay familiar; what must be clearly better |
| **How should they feel afterwards?** One emotion, concrete: safe, in control, proud, hungry, rested | Colour, motion, tone |
| **What is this product's world?** Its objects, places, materials, light, gestures, signs | The palette, the shapes, the drawing |
| **What does it refuse to be?** | What never appears, even if it is usual in the category |

Then rank the features: what serves the first two lines is in sight; preferences and rare things are one step away;
what serves none goes to «later». Name each screen's one sentence of purpose. If the title and the main button do not tell
it on their own, the screen is not decided.

## What attractive means

Not «modern», «clean» or «premium»: those words cannot be checked. A screen is attractive when all eight are true, looking
at the picture:

| # | It is true that | How to check |
|---|---|---|
| 1 | **One thing leads.** The eye lands in one place, and that place is the answer to why the app was opened | Shrink the picture to a thumbnail, or blur it: the subject and the state are still understood |
| 2 | **It belongs to this product.** One image, shape or instrument that no other app would have | Cover the name and swap the accent: could a competitor use it unchanged? Then no |
| 3 | **The colour has a source and a job.** It comes from the product's world, covers a real surface, and changes when something changes | Say where each colour comes from and what it means. A colour with no answer goes |
| 4 | **There is contrast of scale.** Big is clearly big, small is clearly small, and there is air round what matters | At most three text sizes doing the work; the largest at least twice the body |
| 5 | **There are planes.** Something at the back, content on it, the system's glass on top; nothing collides at rest | Name the planes, two or three. Everything at one level is flat; more than three is noise |
| 6 | **It feels made by one hand.** Corners, weights, icons, margins and pictures follow one rule | The side-by-side test below |
| 7 | **It is comfortable.** Readable at arm's length and at the largest text, main action within the thumb's reach, contrast above the minimum in every appearance | Measured, never by eye |
| 8 | **State shows on the thing itself.** Closed, lit, broken, full: the object changes, and a word says it | In grayscale, two states are still told apart |

Three of these missing is a wireframe with colour. Fix them in this order: 1, 2, 3; the rest seldom saves a screen
that fails the first.

## The product's own idea

One shape or image from the product's world that can carry its state, drawn once and used at every size.

1. List what belongs to that world: objects, places, instruments, materials, maps, signs. At least a dozen, from different
   families. Cross out the first two that everybody in the category uses, and their plain opposite.
2. Keep the ones that can **change with the state**. A shape that only decorates is a logo. Write a sentence for each
   state change: «the tide rises», «the shutter opens», «the thread is cut». If there is no verb, it is not the one.
3. Draw it with few, thick, closed forms, so that it holds at 20 points and at 300.
4. Use it in four sizes: the **app icon**; the **large object** on the main screen, with its states; the **small mark** in a
   list, a widget or a tab (a custom SF Symbol made from Apple's template, or a small drawing); and the
   **transition**, where the small one becomes the large one.
5. The state changes the *form* and not only the hue: open, lit, cut, crossed. Then it survives grayscale, tinted
   widgets and colour blindness.

A moment that surprises (the idea coming to life) happens once or twice in the whole product: where it matters to the person and is
what the product is for. Reward the product's own unit of progress on the control itself, not on a congratulation screen.

It stays quiet elsewhere: one large instance per screen; never as a pattern in the background or beside every heading;
never the icon's tile pasted inside the app. Light is allowed as *state* (the thing is on), never as decoration.
A product that lives on other people's content (photos, music, places) may need no drawn idea: that content is the image,
and the idea is how it is framed.

## Lists, rows and collections

The commonest reason a finished design looks generic: a white box, rows of the same height, the same symbol in each, a
grey line of detail and a pill on the right. Before drawing a list, count what it holds and ask what the person does with it.

| What there is | Draw |
|---|---|
| One, and it is the subject | It is the screen, not a row |
| Two to six things the person knows by name (places, devices, accounts, people) | **Objects, not rows**: large pieces in a grid or a strip, each with its own image, colour or state, whole piece tappable. One per line at the largest text sizes |
| A few things compared by a value | The value leads, large, aligned; the name is second |
| Many alike, scanned (messages, files, songs) | A real native list. The difference between rows (who, what, how much) leads, not a decoration |
| Settings, forms | The native grouped form, plain. Here generic is right |
| Two to four things that are on or off and belong together | Tiles that are the control: the whole tile looks on or off, says «On» or «Off» in words, and has a small round button at its top trailing corner, empty when off and full of colour when on: without it nobody knows that it can be pressed (`.onoff`). A tap anywhere changes it, and it is one `Toggle` for VoiceOver. What turning it on does goes in a line under the group, never in place of the state. A small switch in the corner of a card is a settings row in disguise; a long list of settings keeps the system's switch |

Then look at the rows and correct:

- **Do not break what people recognise.** An inbox, a playlist or a calendar keeps its arrangement; the product's idea goes
  beside it or inside the row (a row that is also its own progress bar), not in its place.
- **The same symbol in every row says nothing.** Show what differs (its picture, its state, its initial value) or remove it.
- **A column of equal buttons** competes with the main action: let the whole row act, or give the button the
  quietest fill. The strongest fill on the screen belongs to one button.
- **The second line earns its place** or it goes: a type, a format or a date nobody uses to choose is noise.
- **No box unless it groups.** Try, in order: space, a hairline, a tinted ground, a card.
- **The selected or active one is seen from across the room**, and not only by a tick.
- **What needs attention inside shows outside**: the row or tab says so (unread, failed, expiring) before anybody opens it.
- **The empty half.** With few things, the subject grows or the pieces do; never a short list floating over nothing.

## Components with character

The behaviour is the system's; the look is the product's. That is personalising, and it is expected of a finished design.
Take the first that is enough:

1. **The system's component with the product's tokens**: tint, prominent style, shape, control size, text style, material.
2. **Its official styling point**: a `ButtonStyle`, `ToggleStyle`, `LabelStyle`, `ProgressViewStyle`, `ContainerBackground`,
   list row background; on Android the component's `colors`, `shapes` and slots. Focus, VoiceOver, sizes and states remain.
3. **A composition**: standard pieces put together as this product needs. Most of what gives character lives here (a state
   panel, a door, a meter with its words and its button).
4. **A drawing of your own** (Canvas, Shape, Chart) for the content that is only this product's. Give it a label, a value and,
   if it is touched, a standard control over it.
5. A control of your own only by the rule in [design-system.md](design-system.md) › The component inventory.

**With a component library**: put the product's palette in its theme, use its components in levels 1 and 2 (cards, button styles,
the switch, the text field, the form style), and build level 3 on top of them. What the library lacks and the product repeats is
proposed to the person as an addition to the library; it is not hidden in one screen. **With none**, the system's components plus
a small file of styles of the product, the ones this file and `COMPONENTS.md` name: the level asked for is the same, and what
changes is who maintains it.

Bars, tab bars, sheets, alerts, menus and the keyboard stay the system's. The content passes under them and gives them its colour.

## One product on every screen

Put **all** the screens of all the platforms side by side, small, in one picture (`capture.mjs` draws them) and ask, in this order:

1. Which one seems to be from another app? Start with widgets, empty states, errors, settings and the smallest
   platform: they are drawn last and in a hurry.
2. Does the same thing look the same everywhere: one drawing per state, one name, one colour, one icon?
3. Does the main action have the same weight and place on every screen of a platform?
4. Do headings, margins, corners and pictures follow one rule?
5. Is there rhythm? One strong screen, then quieter ones. All strong is as tiring as all flat.
6. Does each device do the part it does best, and more space bring more columns or what was hidden, never a larger phone?
7. Does each platform use the same idea in **its** way: full screen on the phone, half a screen on the television, beside a
   sidebar on the Mac, a single mark on the watch?

Correct the odd one towards the chosen direction, not all the others towards it.

## What surrounds the app

A widget, a notification, a QR, a page the app serves, an e-mail, a printed sheet, the television that waits for the phone:
for the person, all that is the product. Design it with the same colours, idea, words and care, and with its states.

- **A code to scan**: large, dark on a white tile with its quiet margin, on the product's own dark or deep ground; one sentence
  with what the person gets; at most three numbered steps when they change device; an address and a short code for those
  who cannot scan. If it carries the icon in the centre, use high error correction and **decode it** before showing it.
- **A page opened from it**: one thing per screen, usable with a thumb, no menu and no navigation of the app; the button says what it does;
  the end says where to continue («sigue en la tele»). It says what is true about privacy, and nothing more.
- **Two devices at once**: each says what the other is doing, and both have a way out.

## Words

- **Write the action, then the result.** The button names what will happen and to what; one term per thing in the whole
  product, with a list in `PRODUCT.md` of the word used, the ones avoided and what it means.
- **What the person gains goes first**, then what they must do.
- **Say the state in words a neighbour would use.** If a technical name is needed, it goes second.
- **Concrete over adjectives.** A figure, a name, a place. Remove *easy, fast, simply, powerful, seamless*: if the claim is
  true, the screen shows it. Never invent a figure, a review, a guarantee or a speed.
- **The error says what happened, what it means now and the way out**, in that order; it blames nobody.
- **The text does not repeat the title.** If it does, delete it.
- Go through the texts four times, one thing at a time: is it understood; does it sound like one person; is every line needed; is it
  true. Then read them aloud in the picture, in every language: a label is judged where it lives.

## The critique

After the checks pass. Look at the pictures, not at the code, and as if someone else had drawn them.

1. **First look, two seconds.** Write what you saw first, what the screen seems to be for and what you feel. Compare it with the
   seven answers. If they do not match, stop and redo the hierarchy.
2. **The eight points** of «What attractive means», yes or no, naming the element. No points for intention.
3. **What here is generic?** Name the most ordinary element of the screen. It is almost always a list, a card or an icon.
   Improve that one before polishing anything else.
4. **Remove.** Take away one element at a time, in your mind. If nothing is missed, delete it.
5. **Two people**: whoever uses it for the first time, and whoever is in a hurry with bad light, large text or no colour
   vision. Do the main task as each one, tap by tap. Where do they hesitate?
   Then explain the screen aloud to the first one: whatever you had to add is missing from the design.
6. **The extremes**: no content, one, a hundred; the longest name; the worst state. The design is as good as its worst state.
7. **Side by side** (previous section).
8. **Say it straight**: the two best things, which must not be lost; the three weakest, each with its reason and
   its exact change. Then make the change and look again. Three rounds at most; if it still fails, the idea is wrong,
   not the finish: go back to the options.

Write the first look and the three weakest in `REVIEW.md`. A critique that finds nothing was not done: look at the lists, the
widget and the largest text. Do not ask the person to find what you can see.
