# [Product name]: requirements

<!-- native-app-designer 1.1.0 · layout 1 -->

**Last updated:** YYYY-MM-DD

Everything the designer needs from the person before designing, and the design is made from it. A statement that is
not the person's own word is marked *assumed*, *inferred from <file>* or *open*. A section still being settled keeps
the marker `<!-- open -->`.

## Technical requirements
<!-- open -->
Where the product runs. Each cell is the person's word, *inferred from <file>* or *assumed*; «no» in the first row for
a platform that is not in the first version. Keep these row labels: the checks read them. The design is made for iOS,
iPadOS, macOS, tvOS and watchOS 27 or later and for Android 13 (API 33) or later, never for an older system.

| | iPhone | iPad | Mac | Apple TV | Apple Watch | Android |
|---|---|---|---|---|---|---|
| In the first version | | | | | | |
| Minimum OS | | | | | | |
| Built with | | | | | | |
| Devices and window sizes | | | | | | |
| Kind of app | | | | | | |
| Input | | | | | | |
| Distribution | | | | | | |

- **Capabilities and permissions:** [each with what it is for and what works without it]
- **System integrations:** [notifications, widgets, share, files, shortcuts, the menu bar, the Dock]
- **What the minimum OS rules out:** [what `availability.md` dates after the minimum, each with its fallback;
  «nothing» when the minimum is the current version]
- **What this session can verify:** [static HTML + CSS checks (`tokens.py`, `check_design.py`) and live browser audit]

## Conventions
<!-- open -->
What already exists and the design must respect.

- **A project exists:** [no: from scratch · yes: where, and what was read in it]
- **Palette:** [one for every platform · one per platform] — decided by [the person / assumed]
- **Colour and token names to keep:** [the project's or the person's own names, or «none: the designer names them»]
- **Components or a design system to reuse:** [names and where they live, or «none»]
- **What must not change:** [screens, names, flows the person wants left as they are]

## Scope
<!-- open -->
**The one job:** [what the product exists to let a person do]
**The main flow:** [the steps of that job, from opening the app to done]

**First version**

| # | It must | For which need | Met when |
|---|---|---|---|
| 1 | | | |

**Later:**
**Out of scope, and why:**
**What the platforms and stores oblige:** [account deletion, sign-in equivalence, permissions and their purpose,
purchases, notifications, declarations]

## Content and data
<!-- open -->
- **The things the product holds:** [each object, and what happens to it over time: created, changed, expired, removed]
- **Real content, at its extremes:** [the longest name, the largest amount, none at all, hundreds]
- **Where the data comes from:** [on the device · a backend that exists · a backend to come; what is unknown is *open*, never invented]
- **Without a connection:**
- **Languages:** [list; say if one is right to left]

## Constraints
<!-- open -->
- **Accounts:**
- **Payments:**
- **Accessibility target:**
- **Anything else that is fixed:**

## Judged right when
<!-- open -->
[Who says the design is right, and what would show it: the person completes the main flow without help, a list of
screens agreed, a date.]

## Open questions

| # | Question | Recommended answer | Who can answer | What it blocks |
|---|---|---|---|---|
| 1 | | | | |
