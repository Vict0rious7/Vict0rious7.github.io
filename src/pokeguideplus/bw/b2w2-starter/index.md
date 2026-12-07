---
description: A shiny starter in Pokémon Black 2 and White 2 by RNG manipulation, with PokeFinderPlus and PokeTimerPlus, including how to deal with the two people walking near Bianca.
status: method-proven
facts:
  You need: A [calibrated](/pokeguideplus/bw/calibration/) profile with your [TID and SID](/pokeguideplus/bw/tid-sid/), a save in front of Bianca at the Aspertia City lookout, after her first conversation
  Time: Often a dozen attempts or more
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.2.0
checked: 2026-12-06
---

The Black 2 and White 2 starter is one of the more stubborn Gen 5 targets: you have no Chatot yet, Timer0 varies more
than in Black and White, and **two people walking around** near Bianca move the RNG by a varying amount while the game
shows the season screen.

If you go as fast as possible, those two move the RNG by **4 advances** most often (about a third of the time); 0 to
12 are possible. So you aim for a target exactly 4 advances in, and fix the cases where they move differently.

## 1. Pick a target {#target}

Prepared a perfect starter during the [ID guide](/pokeguideplus/bw/tid-sid/#starter-target)? Use that seed and skip
to [step 2](#attempt).

Otherwise, **Gen 5 → Static**, Searcher, with your profile:

1. *Initial IV Advances* and *Max IV Advances* 0; *Initial Advances* **4**, *Max Advances* **0**.
2. One day as the date range (your starter's met date).
3. *Category* Starters, your starter, *Shiny* Star/Square, a nature and gender if you like.
4. **Search**, and pick a result with a short wait: you'll repeat this many times. Note the date, time and buttons,
   and the result's **IVs**: they're how you'll check your seed.

## 2. The attempt {#attempt}

PokeTimerPlus: **BW / B2W2**, *Mode* Standard, *Target second* from the result; note the minutes before target.

1. Set the date, then the time minus those minutes; confirm at the same moment you press **Start**.
2. Back to the menu; on the last beep start the game, holding the result's buttons until the star appears.
3. Continue, and **mash A** at once to make the season screen fade faster, then keep mashing to take your starter.
   Once Bianca starts talking, the walkers can't move anymore.

## 3. Not shiny? Check the seed {#check}

Calculate the starter's IVs: [**IV Calculator**](/pokeguideplus/iv-calculator/), the starter, its nature, **characteristic**, level and stats. Compare
the IVs with your target's (not the nature: it changes with the advance, the IVs don't).

- **The IVs don't match**: you missed the seed (most often another Timer0). Just try again.
- **The IVs match**: you hit the seed, but the walkers moved by something other than 4. Trying again from the same
  save gives the same result. **Reposition them**: load the game normally, stand next to Bianca for 5 to 10 seconds,
  and save. Their saved positions change, and so will their effect next time.

Use the characteristic first: it narrows one stat to a few values (for example 14, 19, 24 or 29) and often rules a
seed out at a glance. PokeFinderPlus uses today's characteristic names, which differ from the original game for two
of them in English.

After 30 attempts without hitting the seed's IVs, do one [calibration attempt](/pokeguideplus/bw/calibration/#attempt)
(Unova Link needle) on your target date and time. Right second but always another Timer0: keep going, or pick a target
on another date or with other buttons, where your usual Timer0 may come up more.
