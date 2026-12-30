---
description: A shiny starter in Pokémon Black and White by RNG manipulation, with PokeFinderPlus and PokeTimerPlus. Usually a handful of attempts.
status: established
facts:
  You need: A [calibrated](/pokeguideplus/bw/calibration/) profile with your [TID and SID](/pokeguideplus/bw/tid-sid/), a save in front of the starter gift box in your room
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.2.0
checked: 2026-12-30
---

No one walks around in your room, so the starter in Black and White is a clean target: hit the seed, take the
Pokémon, done.

## 1. Pick a target {#target}

Prepared a perfect starter during the [ID guide](/pokeguideplus/bw/tid-sid/#starter-target)? Use that seed and skip
to [step 2](#attempt).

Otherwise, **Gen 5 → Static**, Searcher, with your profile:

1. *Initial IV Advances*, *Max IV Advances* and *Initial Advances* **0**; *Max Advances* **0** for a plain shiny.
2. One day as the date range (your starter's met date).
3. *Category* Starters, your starter, *Shiny* Star/Square, a nature and gender if you like. For a plain shiny you can
   allow only 0 to 2 keypresses in your profile: easier to hold.
4. **Search** and pick a result with a comfortable second. Note the date, time and buttons.

More than a shiny (a few perfect IVs) takes long date ranges or many saves to advance: prepare it with your IDs
instead.

## 2. The attempt {#attempt}

PokeTimerPlus: **BW / B2W2**, *Mode* Standard, *Target second* from the result; note the minutes before target.

Save on the target's date before your first attempt: loading on a later date than your last save uses
[1 advance](/pokeguideplus/bw/noise/#new-day).

1. Set the date, then the time minus those minutes; confirm at the same moment you press **Start**.
2. Back to the menu; on the last beep start the game, holding the result's buttons until the star appears.
3. Continue your game (C-Gear off if asked). If your target needs advances, **save** once per advance (see below).
4. Take your starter.

### Advancing by saving {#advance}

If your target isn't the seed's first advance, generate the seed in the **Generator** tab and count how many advances
separate it from the first one shown. Each save is one advance. To keep track over many saves, read the needle of the
save clock against the *Chatot* column:

| Chatot value | Needle starts at |
|---|---|
| 0–12 | ↑ |
| 13–24 | ↗ |
| 25–36 | → |
| 37–49 | ↘ |
| 50–61 | ↓ |
| 62–74 | ↙ |
| 75–86 | ← |
| 87–99 | ↖ |

Values on a boundary (12, 13…) can show either neighbour. Stop one advance before the target, then take the starter.

## 3. Not shiny? {#troubleshooting}

Check the date, time, minutes before target and the buttons, and try 4 or 5 more times: you may simply be getting your
other Timer0.

Still nothing: do one [calibration attempt](/pokeguideplus/bw/calibration/#attempt) on your target date and time
instead of taking the starter. Right second, other Timer0 every time: this date and time favour your other Timer0;
pick another target, or set your profile's Timer0 to that value and search again.
