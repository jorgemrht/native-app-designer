# Apple technologies: cars, games, AR, home, health, payments in person, Pencil, Apple Pay, Wallet

> What decides the design when an app uses one of these, for iOS, iPadOS, macOS, tvOS and watchOS 27. Read only the section
> the product needs; everyday patterns are in [apple-patterns.md](apple-patterns.md) and
> [apple-patterns-2.md](apple-patterns-2.md) (Sign in with Apple is P3 of the first).
> «(not certain)» marks what Apple leaves open. System sheets named here are drawn as labelled placeholders, never restyled.

## Contents

- CarPlay · Games · Augmented reality · Home accessories · Health data · Workouts and Activity rings · Care and research
- Messages apps and stickers · Tap to Pay on iPhone · Checking someone's ID · Scanning a code · Scanning tags (NFC) ·
  Nearby interactions
- Apple Pencil and Scribble · Camera Control · Music recognition · Apple Pay · Wallet · App Clips

## CarPlay

- **Nothing is drawn freehand.** The system has templates by kind of app (audio, communication, navigation…) and lays
  them out for every car screen, touch or knob. The design delivers which template, the hierarchy, the texts and the
  images at @2x and @3x.
- It works with the iPhone locked and out of reach. Setup happens before driving; nothing in the car sends people to the
  phone.
- A problem is told on the car's screen, only when unavoidable, in words that need no phone.
- Few choices, few taps, what matters in the upper half, no decoration. What can be tapped has a colour nothing else
  uses. Light and dark, legible at night and in direct sun.
- Audio starts when the person chooses, except to resume what was interrupted or in an app with a single source. Now
  Playing appears as soon as there is sound, without waiting for the artwork. The app never changes the car's volume.
- Icon: the iPhone's, never on black; 120 and 180 px. A Live Activity or a small widget in the car: patterns-2 › P11.
- **States.** Loading the selection (the system's spinner); playing; interrupted; error; setup not done.

## Games

- The game's world gives colour and type; the system's rules hold for its menus, text minimums, control sizes and safe
  areas.
- **First run.** Playable as soon as it installs, the rest downloads behind: the first download is enough to judge the
  game and takes under 30 minutes to arrive; a loading view has the game's own style, with hints. Defaults come from the
  device (resolution, paired controller, accessibility settings), not from a settings screen. The tutorial is the first
  level; written help is only a reference.
- **Menus** legible at 16:10, 19.5:9 and 4:3 and in every orientation offered: relative layout, nothing important covered.
- **Input.** Playable with what the device brings: touch; keyboard and pointer; remote. A controller is an extra; only
  on Apple TV may it be required, and then the game asks for it politely.
- **Touch controls.** Movement on the left, camera on the right, frequent buttons near the thumbs but outside those two
  zones, menus at the top, all clear of the Dynamic Island and the Home indicator. 44 pt for constant use, 28 pt only
  for menus and the like. The stick appears where the thumb lands; the camera moves by dragging, without a second stick.
- Each button shows its action (a hand, a sword), not A, X or R1; pressed, it glows around the finger, with sound and
  haptic. Show only those that serve now; before adding one, let people tap the object, or join variants in one (tap and
  hold).
- **Controller in menus**: A activates, B goes back, shoulders change section, stick or D-pad move, Menu pauses. Hints
  use the symbols of the controller connected. **Keyboard**: single keys near W A S D, Command rather than Control, all
  remappable; Esc opens settings.
- **The player adjusts** text size, control mapping, intensity of motion and balance of sound. Progress follows them to
  their other devices (GameSave), with a notice for offline play and conflicts.
- **Game Center.** Apple's access point in a corner of the main menu or settings, never in play, cinematics or the
  tutorial, with room for its expanded form and no control beside it. It opens the system's overlay (full screen on
  Apple TV): don't redraw it; pause behind it.
  - Own links use Apple's artwork untouched and Apple's words: Achievements, Leaderboards, Challenges, Game Center
    Profile, Add Friends.
  - Achievement: title and description of two lines at most; its own image, 1024 × 1024 px, centred for a circular mask.
  - Challenge: one to five minutes, played alone, opens on the exact level, never total progress. Party code: visible
    and typeable; people can join late, leave and return.
  - Images: leaderboard 1024 × 1024 px, cropped to 1024 × 624; challenge and activity 3840 × 2160, safe centre 2930 ×
    1534, nothing important under the title at the bottom. Apple TV: achievement 640 × 640, layered leaderboard 1318 ×
    742, dashboard logo 1200 × 360. Apple Watch has no Game Center screens: they show on the iPhone.
- **Mac window**: resizable, with a minimum size, and the system's full screen, without changing the display mode.
- **States.** Downloading the rest; paused; controller lost; offline; signed out of Game Center; sync conflict.

## Augmented reality

- iPhone and iPad. On a device that can't do it the entry point is absent, not an error.
- **States to draw.** Looking for a surface (the system's coaching view, the rest of the interface hidden); ready to
  place; placed; a problem (dark, too fast, no surface); interrupted and finding its place again, which can be
  cancelled; start again, always at hand.
- The camera fills the screen. An indicator lies on the surface to show where the object goes; a tap places it at once
  and its position is refined afterwards.
- One finger moves, two turn; touching near the object is enough. Scaling only where real size doesn't matter, never for
  furniture on sale.
- Fixed controls and important text stay on the screen, translucent, within reach of the hands that hold the device. A
  label in the scene faces the person at a constant size. A mark at the edge points to an object out of view.
- Words anyone knows: "Try moving your phone more slowly", "Try turning on more lights and moving around". Never plane,
  tracking or anchor.
- Sessions short, movement introduced little by little, no sweeping gestures: people can't see what is around them.
- Apple's AR glyph only opens AR; free space of a tenth of its height. The badge on product photos: same corner always,
  and only if some products lack AR.

## Home accessories

- Setup opens with the system's flow (name, network, pairing, room); the product's own extras come once the accessory
  works. An account is optional and later.
- Homes, rooms, zones and scenes are those of the Home app: never ask people to build them again, and write to them only
  with permission. If the two disagree, Home wins.
- On screen: home, room, zone, accessory, scene, automation. Never service, characteristic or action set: name the thing
  (ceiling fan light, brightness).
- The accessory's detail shows its room and zone, and the home if there are several.
- Names: letters, numbers, spaces and apostrophes, starting and ending with a letter or a number; no emoji, brand, model
  or room. If one breaks this, say why and offer another.
- Camera: nothing covers the image; a microphone button only with two-way audio.
- After setup, one or two Siri phrases with the name the person chose. No shortcut for what Home already does by voice.
- HomeKit's icon is Apple's art, indicates only, and is no button nor a word in a sentence. "Works with HomeKit", not
  "HomeKit bulbs" or "HomeKit unlocked the door". The app is "Apple Home".
- **States.** Not set up; unreachable; changing; on; off; no permission for the home.

## Health data

- Ask on the system's health permission screen when the feature needs it, never at launch. The product adds a few
  sentences of why; it draws no copy of that screen, and no screen to manage what is shared: that lives in Settings.
- An app with no health or fitness function doesn't ask.
- In text, "Apple Health", with the system's translation of Health; never "HealthKit". Its icon: Apple's file, name
  beside it, not smaller than its neighbours, a tenth of its height free, no mask, border or shadow, never a button. No
  screenshots of the Health app.
- iPhone, iPad and watch. **States.** Not asked; partly granted; refused (the app can't tell a refusal to read from no
  data: not certain), with manual entry where it makes sense.

## Workouts and Activity rings

- **Workouts** (iPhone, iPad, watch; the watch screens are in [apple-watch.md](apple-watch.md)): during a session only
  its metrics and controls, large and high in contrast; a look that says it is active; feedback on start and stop; a
  summary at the end, which may include the rings; a session of a few seconds is discarded or asked about. If a sensor
  cannot measure, say what is still recorded.
- **Activity rings**: only Move, Exercise and Stand, for one named person, with `HKActivityRingView`, and those three
  never in another ring. On black, colours, opacity and margins untouched (clear margin at least the gap between rings),
  best inside a circle that keeps black around them; never as decoration, in a notification or an app icon, nor redrawn
  for other data; other rings on the screen look different. iPhone without a watch shows only Move: draw both. Not on
  Mac or Apple TV.
- A figure or label for one ring takes its colour: Move RGB 250, 17, 79; Exercise 166, 255, 0; Stand 0, 255, 246. A
  notification may speak of activity in its own terms, not repeat what the system already sends.

## Care and research

iPhone and iPad.

- **Care task**: title and schedule always; instructions and limits if needed; a medicine by its commercial name. Its
  form follows its steps: one step, a row with a check button; with a note, the same plus the instruction; something
  that just happens (nausea), a Log button that records the time; several doses, a checklist if each needs words, a grid
  of buttons if one word is enough.
- The care team is on cards with call, message, mail and directions. Several pending tasks go in one notification, where
  they can be marked.
- **Treatment chart**: side by side the two things that explain each other (doses and pain), with the unit of time.
- **A study's first run**, in this order: introduction (returning people sign in here), eligibility, consent, access to
  data.
- **Consent** in sections of one idea with Learn More; the whole document readable before agreeing; then signature and a
  copy to keep.
- **Active task** (walk, tap, speak): how to do it, what it needs, and a clear end. Questionnaires: patterns › P10.
- Always reachable: a profile with the data, the consent, the privacy policy and how to leave; and progress that
  encourages.

## Messages apps and stickers

- iPhone and iPad. Two views: compact, as tall as the keyboard, and expanded. Draw both; the essential is solved in the
  compact one.
- Typing only in the expanded one: in the compact one the keyboard covers the content.
- One purpose: something from the main app worth sharing, or a small joint decision.
- Stickers read over any ground, turned and scaled; each has a description in every language. One size per pack, at @3x:
  small 300, regular 408, large 618 px square; 500 KB at most; PNG, APNG, GIF, or JPEG without transparency.
- Icon: wide, square corners, 148 × 110, 143 × 100, 120 × 90, 64 × 48 and 54 × 40 px at @2x; Settings 58 × 58; store
  1024 × 1024.

## Tap to Pay on iPhone

- iPhone only; for the person who charges. The checkout always offers it without scrolling, enabled or not: if the terms
  are pending, the tap opens them and then the payment screen.
- Label "Tap to Pay on iPhone", or "Tap to Pay" if there is no room; symbol `wave.3.right.circle`; never Apple's logo.
  Its colour and shape are the product's. If it is the only method, the existing Charge button serves.
- The final amount is settled first: tip and payment type come before the system's screen.
- **States.** Preparing (progress shown, button still available); authorizing; approved; declined; unreadable card; iOS
  too old. Approved and declined both offer a receipt; a failure offers another method or another try.
- The terms are accepted before the first customer, by an administrator; anyone else gets an explanation. A tutorial
  after them, and in help.
- Reading a card without charging is a separate button (Look Up, Store Card, Verify, Refund) that never says Tap to Pay.

## Checking someone's ID

Reading another person's mobile ID in person; iPhone only. The person's own identity is under Wallet.

- Two requests. Display only: the system shows name, age or photo and the app receives nothing; the default. Data
  transfer: only with a legal need, and an extra entitlement.
- Ask for "at least 18", never the age or the birth date.
- Button Verify Age or Verify Identity, without an NFC or QR symbol or Apple's logo.
- After looking, two answers for the staff: Matches Person, Doesn't Match Person.

## Scanning a code

- **Build with.** `DataScannerViewController` (VisionKit, iOS 16, not on the Mac), full screen, with
  `recognizedDataTypes: [.barcode(symbologies: [.qr])]`, `isGuidanceEnabled` and `isHighlightingEnabled`: the system
  gives the guidance and the highlight. Check `isSupported` and `isAvailable`.
- **Looks like.** The live image fills the screen; a close button and the title float on it in glass; one line says what
  to point at. When it finds the code it goes on by itself: no shutter, no «scan» button, no frame that must be matched.
- **States.** Looking; found but it isn't valid, said in the same line and still looking; no camera permission, with the
  way to Settings and another way in (the file, the photo, typing it).
- **A QR the product shows** is part of its brand and still has to be read: `CIQRCodeGenerator` with correction level H,
  dots with round corners, the three corners as rounded rings in the product's deep colour, the icon in the centre at a
  quarter of the side or less, and white paper with a margin around it, also in dark. Scan it with a real phone before
  approving it.

## Scanning tags (NFC)

- iPhone and iPad (not certain on which iPads: draw the device that can't, with another way in).
- The sheet is the system's (Ready to Scan, one sentence, Cancel); only the sentence is yours: short, complete, names
  the object, ends in a period, and changes for the next one ("Now hold your iPhone near another toy.").
- Say "scan" or "hold near", never "tap" or "touch"; never "NFC" or "tag".
- There is always a button in the app to scan, even if the phone also reads in the background, where the system shows a
  notification that opens the app: land on that object.

## Nearby interactions

- iPhone gives distance and direction; the watch only distance, with the app open. Not on Mac or TV.
- Never the only way to do the task.
- Continuous feedback that changes with distance: an arrow when far, a pulsing circle when close. Sight while people
  look at the screen; sound and haptics while they look around.
- **States.** Not asked; denied; searching; far; near; distance without direction (out of the sensor's view); lost.
- Works best in portrait: suggest it with the drawing, not an order. Say in the first use that people or furniture in
  between weaken it.

## Apple Pencil and Scribble

- iPad. In an app for drawing, writing or marking up, the Pencil marks the moment it touches: no button or mode first.
  Controls answer the Pencil too, never only the finger.
- No fixed control where the left or the right hand rests; if it can be covered, people can move it to the other side.
- **Scribble**: any text field takes handwriting (not passwords) without a tap first. Make it wide beforehand; while
  someone writes it does not move, grow, scroll or show completions, and the placeholder goes. Accept writing where it
  is natural, such as the space under a list.
- **Double tap and squeeze** follow what the person set in the system. A behaviour of your own is optional, visible, off
  by default, one quick action, easy to undo, never deleting or changing content. What a squeeze opens appears beside
  the tip.
- **Hover** previews the mark (size, colour, at a middle value, steady with height) and never acts. **Barrel roll** only
  changes the mark. Pressure and tilt change continuous things: thickness, opacity.
- PencilKit's tool picker has undo and redo in regular width, not in compact: there, put both in a toolbar.
- Marks over a PDF or a photo keep their colours in dark; on a blank canvas they adapt.

## Camera Control

For iPhone apps with a camera of their own.

- The system draws an overlay beside the physical button, in portrait and landscape. Keep controls out of that area and
  let the viewfinder fill the screen under it; while it shows, don't repeat its controls.
- Two kinds: a slider for a range, with its unit (EV, %) and its common values marked; a picker for options. Zoom and
  exposure are the system's, ready to include.
- Each has a short name and an SF Symbol, never a custom one; the symbol doesn't show the state.
- The most used in the middle. The set is fixed while running: disable what the mode doesn't use.
- It also opens the camera from a locked device: patterns-2 › P4.

## Music recognition

- The microphone is asked for with its reason and stops as soon as there is a match or enough sound: listening, found,
  not found; no permanent listening.
- Saving recognised songs to the person's library is an option they turn on first.
- **Playing or choosing Apple Music** (MusicKit):
  - Permission with its reason. People choose in the system's picker (`musicPicker`, 27; iPhone and iPad only),
    one or several songs: don't draw a catalogue of your own for that.
  - Without a subscription the picker shows only the person's library: that still works, and beside it a button opens
    the system's subscription offer (`musicSubscriptionOffer`), only for whoever can subscribe.
  - Decide whether it plays in the app's own queue or in the Music app's; the second one goes on when the app closes,
    and the app sees only the current song.
  - Draw: artwork, title, subtitle and controls; preparing; a song that is unavailable in the person's country or account.

## Apple Pay

- **Use.** Physical goods, services, donations and recurring payments for them; never digital goods (In-App Purchase).
- **Build with.** PassKit payment button and sheet (`PKPaymentButtonType`, `PKPaymentButtonStyle`, `automatic` style;
  SwiftUI `PayWithApplePayButton`, i 16, mac 13, watchOS 9); Apple Pay mark artwork.
- **Rules.**
  - Offer it wherever the device supports it, as the primary (not necessarily sole) option when a card is available; not
    a separate step; never hide or disable the button (when size or colour is missing, highlight it after the tap and
    take people there).
  - Buttons only from Apple's API; types Buy, Pay, Check Out, Continue, Book, Donate, Subscribe, Reload, Add Money, Top
    Up, Order, Rent, Support, Contribute, Tip, plain Apple Pay, Set Up Apple Pay; styles black, white, white with
    outline; the black one on light grounds, the white one on dark, the outlined one only on light with little contrast,
    never on dark or saturated colour, or automatic; no smaller than other payment buttons; right of or above Add to
    Cart; corner radius may match; minimum 100 × 30 pt (plain) or 140 × 30 pt (titled), margins 1/10 of height; leave
    width for the translated title, or the system falls back to the plain button. On a product page it buys that item
    only; in the cart, the cart.
  - A button of your own that starts the payment says neither Apple Pay nor its logo; put the mark or the words
    elsewhere on the same page. The mark: unaltered, as tall as the other brands or taller, a tenth of its height clear;
    "Apple Pay" in plain text only if every method is text. The name is never translated.
  - Set Up Apple Pay lives in settings, the profile or a page in between, only where a card is missing.
  - No account required before buying (offer it on the confirmation page); collect before the sheet what it can't hold:
    gift message, delivery notes, pickup place, several addresses or methods. In it, only what is needed (no address for
    something emailed) and coupons; business name after "Pay", or "Pay <seller> (via <app>)" in a marketplace; line
    items for charges, not products; disclose pending amounts; the sheet shows progress; specific errors up to 128
    characters; confirmation page after.
  - Donation: suggested amounts, Other Amount, and a line that says Donation.
  - Recurring: frequency, trial, and billing start as line items; disclose term, renewal until
    cancelled, what each period gives, charges and how to cancel (required by the store).
- **States.** Not supported (hidden); not set up (Set Up button); sheet; error in a field; authorized; failed;
  cancelled or timed out; confirmed.
- **iPad and Mac.** Same rules on iOS, iPadOS, macOS, watchOS and the web; not on Apple TV.
- **Mistakes.** A custom "Apple Pay" button; the mark used as a button; Apple Pay as a smaller second-step option; an
  extra spinner over the payment sheet.
- **Ask.** What is sold and through which payment provider? Express checkout from the product page? Recurring?

## Wallet

- **Build with.** `AddPassToWalletButton`, `VerifyIdentityWithWalletButton` (i 16, not macOS); Apple's Pass Designer.
  Not on Apple TV.
- Offer the pass when it is created (after buying, on joining), related ones together; if declined, don't suggest it
  again: leave the Add to Apple Wallet button wherever the pass appears. Once added, "View in Wallet" instead. Ask
  before deleting a pass.
- Style by use: boarding pass (one trip), coupon, event ticket (poster or classic), store card (loyalty, balance),
  generic (membership, claim ticket), poster generic (full image, anything else).
- Front: what is critical in the header, the only fields seen when collapsed besides the logo; one primary fact; legal
  text on the back. No text or barcode inside images and nothing essential in them: the watch shows fewer and crops
  them. Quiet ground behind text.
- Images (pt): icon 38 × 38; logo 50 to 160 × 50 (poster and airline passes: 30 to 126 × 30; second logo of a poster
  ticket 12 to 135 × 12); strip 375 × 144; thumbnail 60 to 90 × 90; event background 343 × 503; poster artwork 358 ×
  448, its bottom edge covered; airline footer 268 × 15. Order logo and products 300 × 300 px, opaque ground.
- Give the pass its time and place, so that the system offers it by itself. An alert only for something urgent (a gate
  change), never marketing.
- **Orders**: Track with Apple Wallet on the confirmation and status screens, at once even with partial data. Each
  status in plain words; Issue and Canceled say why and what to do. Tracking link, pickup barcode, a way to contact the
  shop.
- **Identity**: Apple's button, only on a device that supports it, with another method as fallback; at the step that
  needs it, not at sign-up; the least data (over 18, not the birth date), one sentence saying why, and whether and how
  long it is kept. Labels Verify Age, Verify Identity, Continue (more data follows), Verify; always white on black, with
  the light outline on dark screens.
- **States.** Not added; added; declined; updated; expired; identity unavailable.

## App Clips

- **Use.** One task finished on the spot, or a demo, on iPhone and iPad only. **Ask.** Which task, started from where
  (code, link, map)?
- Opens on the step that matters: no splash, tab bar, settings, web view, advertising, download, or account before the
  benefit. Few screens; Apple Pay to pay, Sign in with Apple if an account is unavoidable.
- The task or demo ends without the full app. The system already offers it on the card and in a banner at the top on
  first launch: leave room for that; your own offer comes only at the end or a natural pause. The full app keeps the
  person's session.
- One clip for many businesses shows the business's brand, not the platform's. Links open a specific point. Don't count
  on data stored on the device: the system deletes the clip.
- Card: image 1800 × 1200 px, no text, not a screenshot; title up to 30 characters, subtitle up to 56; button View
  (media, information), Play (games) or Open (the rest).
- Notifications: up to 8 hours after launch, only about the task; longer needs permission.
- App Clip Code: only the one Apple's tools generate, upright, unaltered, never animated. Camera glyph to scan from
  afar; iPhone glyph where people can reach it. A line beside it: "Scan to…", or "Hold your iPhone near the … to…". At
  least 256 × 256 px on screen, 1.9 cm in print, 3.48 cm if it carries a tag, and a tenth of the scanning distance if
  possible (a twentieth at worst). Clear space as wide as the gap between its glyph and its ring.
