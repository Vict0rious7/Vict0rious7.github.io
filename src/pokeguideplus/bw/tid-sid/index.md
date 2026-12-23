---
description: Choose your Trainer ID and Secret ID on a new save of Pokémon Black, White, Black 2 or White 2, optionally so that a perfect-IV starter or roamer will be shiny, with PokeFinderPlus and PokeTimerPlus.
status: established
facts:
  You need: A [calibrated](/pokeguideplus/bw/calibration/) profile, a game you're ready to restart (delete the save with Up + Select + B on the title screen)
  Time: An hour or two
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.2.0
checked: 2026-12-06
---

Shinies need your Secret ID, and in Gen 5 a shiny you meet doesn't reveal it. The reliable way is a **new save** whose
IDs you choose: your Trainer ID is set when you finish naming yourself, from the seed and the advance at that moment.

Any TID and SID can get any nature and IVs as a shiny in Gen 5, so for most targets the IDs themselves don't matter.
Two cases are worth preparing now:

- A **shiny starter with 5 or 6 perfect IVs**. So early in the game you can only advance the RNG by saving, which is
  slow: better to pick IDs that make a quick, perfect starter shiny.
- A **shiny Tornadus or Thundurus with perfect IVs** (Black and White). That preparation is long and isn't covered here
  yet. A shiny one with random IVs works with any IDs: see [the roamer guide](/pokeguideplus/bw/roamers/).

Otherwise, aim for a TID you like: hitting an exact number proves you got the IDs PokeFinderPlus shows.

## 1. Optional: a perfect starter {#starter-target}

Searches with IVs need an **IV Cache**: download it from the assets of PokéFinder's releases page (the "0–5 IV advance"
file), then **Gen 5 Tools → Profile Manager**, edit your profile, *IV Cache* → **Select File**.

1. **Gen 5 → Static**, Searcher: *Category* Starters, your starter. *Initial IV Advances* and *Max IV Advances* 0.
   - Black and White: *Initial Advances* 0, *Max Advances* 10 (each advance is one save in your room).
   - Black 2 and White 2: *Initial Advances* **4**, *Max Advances* 0 (two people near Bianca move the RNG by 4 most
     often; see the [starter guide](/pokeguideplus/bw/b2w2-starter/)).
2. A date range (a month), your IVs, nature and gender. **Not** *Shiny*: your IDs will make it shiny.
3. **Search**, pick a result, and note its **PID**, date, time and buttons. Keep a screenshot: you'll aim for that
   same seed once you have your starter in front of you.

## 2. Find your IDs {#search}

**Gen 5 → IDs**, **Search By**:

1. *Start/End Date*: the days you're willing to set on the console (this becomes your adventure's start date).
2. *Max Advances* 0 to start with.
3. Tick **TID** and type the number you want (without leading zeros), and/or **PID** with your starter's PID. Leave
   **Static/Wild** unticked for a starter.
4. **Search.** No result: widen the dates, raise *Max Advances* (up to about 20 is fine), or allow more keypresses in
   your profile.

Pick a result with a comfortable **second** (higher on a 3DS, which boots slowly). Note its date and time, its
keypresses, and *Advances* − *Initial Advances*: the advances you'll make by hand.

## 3. The attempt {#attempt}

PokeTimerPlus: **BW / B2W2**, *Mode* Standard, *Target second* from the result. Note the minutes before target.

1. Set the console's date, then the time minus those minutes; confirm it at the same moment you press **Start**.
2. Back to the menu. On the last beep, start the game and **hold the result's buttons** until the star appears on the
   top screen.
3. **New Game**: go through the intro, pick your character and name.
4. When the professor asks whether she got your name right, answer **No** once per advance you need: each No is one
   advance. Then answer Yes.
5. Finish the intro. As soon as you can move: menu (X) → your trainer card → flip it. Is that your TID?

## 4. Missed? Find out what you hit {#adjust}

Make a **troubleshooting profile**: a copy of yours with *Timer0 Min* and *Max* spanning every Timer0 you saw while
calibrating, plus one on each side. Use it only for this.

**IDs → Seed Finder**, with that profile: the *TID* you got, the *Date*, *Hour* and *Minute* you aimed for, a
*Second Range* of ±1 (±3 on a 3DS), *Max Advances* your number of advances + 1. **Find.**

- The right result has your keypresses and your number of advances (one off is a miscount).
- Wrong **second**: put it in PokeTimerPlus's *Second hit* and **Update**.
- Right second, other **Timer0**: nothing to fix, just try again. It happens a lot in Black 2 and White 2.
- No result: check the date and time on both sides, then do one more calibration attempt.

Keep going until you get **the exact TID you aimed for**. Taking "whatever PokeFinderPlus says you hit" is how people
end up with the wrong SID and no shinies later.

Then edit your main profile: your **TID** and **SID**. Save the game.
