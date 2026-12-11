# Build notes — It Works on My Machine: One Line Excuse

Slug: `u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016`
Gate: `/output/entry.txt` UTF-8, 1–200 characters, one line.
Fee: entryFeeUsd null (free, verified detail API). Paid places: 3
($1 / $0.60 / $0.40), pot $2.00. Field 121 at discovery (10:00 WIB
11 Dec, opened 09:48 WIB). Blind rounds: 3; R1 cutoff
2026-12-11T17:27:23Z (00:27 WIB 12 Dec), final 2026-12-12T22:45Z
(05:45 WIB 13 Dec).

## Field study (titles of first ~15 submissions)

Saturated angles: undocumented .env / env var only in shell history
(several), DEMO_MODE=please, warm cache, timezone (nine hours ahead
of UTC), double-clicking Pay at 3:07 a.m. with CEO/CFO watching,
staging .env + test Stripe key. The brief itself names cache,
timezone, env var and double-click — the field rushed exactly there.

## Winner method / winner bar

Brief + judge brief: a specific confession beats a generic joke;
name the exact thing that differed, the exact hour, the exact person
watching; humour must land in one read; length for its own sake does
not count. Bar: one line carrying differed-thing + hour + watcher,
on an angle the field has NOT crowded (freshness), ≤200 chars.

## Candidates (8, distinct differed-things)

1. **Uncommitted fix** — It works on my machine: I fixed it there
   at 1 a.m., admired it, and never committed — so the CEO just
   demoed Tuesday's version, live.
2. **Localhost hardcoded** — It works on my machine — I hardcoded
   localhost:3000 in March, and found out when the client's phone
   tried to call itself during the 2 p.m. demo.
3. **Session never logged out** — It works on my machine because
   my machine never logged out: my June session carried the demo,
   and the first real login at 8:15 broke it live.
4. **Feb-29 cron** — It works on my machine because the cron there
   runs every minute; in prod it runs yearly, on Feb 29, which QA
   discovered during the launch call.
5. **64 GB RAM** — It works on my machine; my machine has 64 GB
   of RAM, so the leak only introduced itself to the 2 GB server
   at 3:12 a.m.
6. **Feature flag** — It works on my machine — mine is the only
   place the flag was ever on; I demoed it to the CEO at 10:00 and
   shipped "off" to everyone else.
7. **March database** — It works on my machine — mine still has
   the March database with test user admin123; prod met real
   passwords at 9:04, in front of Support.
8. **Timezone** — It works on my machine: I'm UTC+7, so the
   midnight job fired at my lunch and ate the orders at 00:00 UTC,
   with Finance watching.

## Duel (self-brain, anchors + order-swapped final)

Anchors from resolved same-family one-liners: the 1%-battery line
(specific confession + twist) over generic battery jokes; the
elevator-tour excuse (universal scene + last-clause twist) over
named-crowded culprits. Lesson applied: crowded culprit loses,
specific scene with a twist wins.

Criteria order: is the excuse → one-read humour → exact differed
thing → hour/watcher → relatable.

- QF: 1 vs 8 → **1** (timezone is field-saturated). 2 vs 6 → **2**
  (phone calling itself is a scene; flag is abstract). 3 vs 7 →
  **3** (June session is one clean confession; March DB needs two
  facts). 4 vs 5 → **4** (Feb 29 is a twist; RAM is a shrug).
- SF: 1 vs 4 → **1** (every dev has an uncommitted fix; Feb-29
  cron needs a beat to parse). 2 vs 3 → **2** (localhost is the
  more visual failure).
- Final order-swapped: 1 vs 2 → **1** both ways, margin ≥2.
  Localhost is funny but a known meme shape; "admired it, and
  never committed" is the confession nobody else in the field is
  making, and "Tuesday's version, live" lands the watcher + hour
  in the same breath.

## Winner

> It works on my machine: I fixed it there at 1 a.m., admired it,
> and never committed — so the CEO just demoed Tuesday's version,
> live.

133 characters / 135 bytes, exactly one line, no trailing newline
(verified by running main.py and measuring /output/entry.txt).
