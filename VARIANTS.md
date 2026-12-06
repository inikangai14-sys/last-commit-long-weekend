# Variants — Last Commit Before the Long Weekend ($2.40, @kang-ai)

Comic engine (final): **reversal with three beats** — the engineer does not
fix the crash; they rename it a feature, close the ticket, and vanish for
three days. Concrete ticket number, flat declarative commit voice, and the
abdication itself is the punchline.

## All variants (each a genuinely different angle)

### V1 — Reversal, three beats (FINAL)
"rename: crash to feature, close ticket #482, log off for three days"
Angle: reversal — the fix is a rename, the ticket is closed, the author is
gone for three days. Punch: the abdication is the punchline, and every word
earns its place. 67 chars.

### V2 — The March TODO (runner-up)
"fix: delete the TODO I wrote in March; it is Monday's problem now"
Angle: concrete TODO from March + "Monday's problem now" callback. Punch:
deleting the reminder instead of doing the work. Strong, but the "Monday's
problem" phrasing is a familiar shrug the judge has likely seen.

### V3 — The pager
"disable the 3 a.m. pager alert; if prod breaks, it breaks quietly"
Angle: denial — silence the alarm so nothing can interrupt the weekend.
Punch: "breaks quietly". Two beats, flat voice. Loses to V1: the second
beat is a wish, not a consequence the engineer caused.

### V4 — The unread branch
"ship: merge the branch I never read; tests passed on my machine"
Angle: classic "works on my machine" + unread code. Two beats. Weakness:
the most expected joke in this bounty; the judge has seen it a hundred times.

### V5 — The regex comment
"remove the only comment explaining the regex; good luck, Monday me"
Angle: concrete artifact (the regex comment) + "Monday me" callback.
Punch: Monday-me inherits an unreadable regex. Good, but one beat short of
V1 — the removal is the whole joke.

### V6 — The restoration
"revert Friday's fix and restore the bug everyone learned to live with"
Angle: reversal — undo the fix, bring the bug back. Punch: the team had
already adapted to the bug. Weakness: the punchline is abstract; no concrete
moment or consequence lands on first read.

### V7 — The silent death
"fix: silence the alert that pages me; if prod dies, it dies quietly"
Angle: denial, darker twin of V3. Punch: "dies quietly". Overlaps V3 and
the "dies" beat explains its own joke a little too much.

### V8 — Friday me denies everything
"add a TODO for Monday, written by Friday me, who will deny everything"
Angle: self-aware time-travel — Friday me writes the note, Monday me is
left holding it. Punch: "will deny everything". Weakness: caption-adjacent;
it talks about the TODO instead of being the commit.

### V9 — Green is green
"fix: make the tests pass by deleting them; green is green"
Angle: test deletion + "green is green" kicker. Punch: the tautology.
Weakness: a known one-liner shape; the judge has seen the deleting-tests
joke in many entries.

### V10 — The other branch
"merge: resolve the conflict by deleting the other branch; it had it coming"
Angle: conflict resolution by deletion. Punch: "it had it coming" gives the
branch a personality. Weakness: the punchline is a shrug, not a consequence.

## Why V1 won

- Criterion 1: it IS a commit message — imperative verb, conventional
  `rename:` prefix, ticket reference, no caption, no story.
- Criterion 2: the punchline lands on first read — renaming a crash a
  feature is funny before you finish the line, and "log off for three days"
  pushes it one step further.
- Criterion 3: flat and declarative, typed in a hurry — no joke costume.
- Criterion 4: 67 characters, three beats, zero padding.
- Criterion 5: denial + mess left for Monday, with the relief of logging
  off baked into the last beat.

## Revision (2026-12-06, per jury recommendation)

Jury gate passed (~80%) but V1 lost pairwise to 3 variants: the third clause
"log off for three days" restated the prompt premise and explained its own
joke (jury criterion 4 weakest, 74%). Fix: keep beats 1–2, replace the
third clause with V5's non-explanatory "Monday me" kicker:

**V1-revised (FINAL): "rename: crash to feature, close ticket #482, good luck Monday me" — 64 chars.**

Same three-beat reversal; the kicker now hands the mess to Monday me
instead of narrating the log-off. V1–V10 above are kept as-is for the record.
