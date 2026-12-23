---
description: Shiny starter in Pokémon Emerald on a GBA or DS, and your Secret ID with it, using PokeFinderPlus and PokeTimerPlus.
status: established
facts:
  You need: A new game of Emerald
  Time: An evening, most of it calibrating
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.3.2
checked: 2026-12-23
---

You can't choose your IDs in Emerald, but you can narrow your Secret ID down to a handful of values while starting the
game, then confirm the right one by hitting a shiny starter.

## How it works {#how}

Your Trainer ID is set when you leave the naming screen, and the game then uses the TID as the RNG's seed. Your Secret
ID is drawn from that RNG a fixed number of advances after the last text box of the intro (the one before you appear
in the truck). If you time that last press, you know roughly which advance the SID came from, so you have a short list
of candidates.

## 1. Time the intro {#intro}

1. Start a new game and stop on the naming screen.
2. In PokeTimerPlus, open **GB / GBA**, RNG **RSE Static**, set **Played on**, *Target frame*
   **950**, *Calibration* 0.
3. Confirm your name and press PokeTimerPlus's **Start** at the same moment (or confirm it on the [pre-timer](/pokeguideplus/timers-and-calibration/#pre-timer)'s last beep, if you turned it on).
4. Go through the intro and stop on the **last text box before the truck**. Press A on the last beep.
5. In the truck, open your Trainer Card and note your **TID**.

The SID is drawn about 50 advances after that press, so aiming at 950 puts it near **advance 1000** counted from your
TID.

## 2. List the candidate SIDs {#candidates}

In PokeFinderPlus: **Gen 3 → IDs**, tab **FRLGE**.

1. *TID*: your TID (in decimal, as on the card).
2. *Initial Advances* **990**, *Max Advances* **20**, then **Generate**.
3. Keep this list. The SID on advance 1000 is your first candidate; its neighbours are the next ones.

## 3. Find a shiny starter for a candidate {#target}

1. In **Profile Manager** (Gen 3), create a profile: *Version* Emerald, your TID, the candidate SID.
2. Open **Gen 3 → Static**, Generator tab, with that profile.
3. *Seed* **0**, *Initial Advances* 0, *Max Advances* 10000, *Offset* 0, *Method* **Method 1**.
4. *Category* Starters, *Pokemon*: the one you want. Filters: *Shiny* Star/Square (add a nature or IVs if you like).
5. **Generate.** Pick a result above about 600: reaching the bag after a reset takes at least 10 seconds.

## 4. Attempts {#attempts}

1. Play until you stand in front of Birch's bag, and **save there**.
2. In PokeTimerPlus (**RSE Static**), set *Target frame* to the advance you picked.
3. Soft reset (A+B+Start+Select) and press PokeTimerPlus's **Start** at the same moment.
4. Skip the intro screens quickly, pick your starter and wait on **"Do you choose this Pokémon?" → YES**.
5. Press A on the last beep, finish the battle's opening, and read the starter's stats and nature (Pokémon → Summary).

## 5. Which advance did you hit? {#adjust}

1. In the Static Generator: *Initial Advances* = target − 50, *Max Advances* 100, *Shiny* Any.
2. Click [**IV Calculator**](/pokeguideplus/iv-calculator/) in the filters, enter the level (5) and the stats, and let it fill the IVs and nature.
3. **Generate.** If nothing matches, widen the range.
4. Type that advance in PokeTimerPlus's *Frame hit* and press **Update**, then try again.

Level 5 stats leave wide IV ranges, so keep the search narrow: a wide range finds false matches.

## 6. Hit, but not shiny? {#wrong-sid}

When the nature and IVs match your target but the starter isn't shiny, your SID is not that candidate. Go back to
[step 3](#target) with the next one from your list (1001, 999, 1002…): change the SID in the profile and find that
SID's nearest shiny. Your calibration carries over.

If nothing between advances 995 and 1005 works, the intro press was likely off by more: start a new game and try
again, or keep checking further out. Both are a gamble; most players land within a few advances.

Once a starter comes out shiny, **that SID is yours**: put it in your profile for every Emerald guide.
