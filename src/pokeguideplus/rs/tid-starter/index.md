---
description: Choose your Trainer ID and Secret ID in Pokémon Ruby and Sapphire (dry battery, seed 5A0), then get a shiny starter, with PokeFinderPlus and PokeTimerPlus.
status: established
facts:
  You need: Ruby or Sapphire with a dry battery, a new game
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.3.2
checked: 2026-12-23
---

The idea: pick the starter you want on some advance, find the TID and SID that make **that** advance shiny, get those
IDs, then hit the advance.

## 1. Pick the starter's advance {#pick}

In PokeFinderPlus: **Gen 3 → Static**, Generator tab. Any Ruby or Sapphire profile will do for now (the IDs don't
matter yet).

1. *Seed* **5A0**, *Initial Advances* 0, *Max Advances* 100000, *Offset* 0, *Method* **Method 1**.
2. *Category* Starters, *Pokemon* your starter. Filters: nature and IVs you want, *Shiny* **Any**.
3. **Generate**, pick a result and copy its **PID**. Don't be too strict: more than three perfect IVs leaves few
   choices.

## 2. Find IDs that make it shiny {#ids}

**Gen 3 → IDs**, tab **RS**:

1. Tick **Dead Battery** (seed 5A0).
2. *Initial Advances* **5000**, *Max Advances* 10000. Going through the intro takes at least about 5,000 advances.
3. In the filter, choose **PID** and paste the PID. **Generate.**
4. Every row is an advance where leaving the intro gives a TID/SID that makes your starter shiny. Pick one and note
   its advance, TID and SID.

## 3. Get the TID {#tid}

PokeTimerPlus: **GB / GBA**, RNG **RSE Static**, **Played on** your console, *Target frame* = the
advance from step 2, *Calibration* 0.

1. Soft reset (A+B+Start+Select) and press PokeTimerPlus's **Start** at the same moment (or reset on the [pre-timer](/pokeguideplus/timers-and-calibration/#pre-timer)'s last beep, if you turned it on).
2. Go through the intro (gender, name) and stop on the **last text box** before the game starts.
3. Press A on the last beep, then check your **Trainer Card**.

Wrong TID? In **Gen 3 → IDs** (RS, Dead Battery), set the filter to **TID**, type the TID you got and **Generate**.
The advance it shows is the one you hit: type it in *Frame hit*, **Update**, reset the game and try again.

## 4. The shiny starter {#starter}

Make a profile in **Profile Manager** (Gen 3): *Version* Ruby or Sapphire, **Dead Battery** ticked, your new TID and
SID. In the Static Generator, set *Shiny* to Star/Square and **Generate**: your chosen advance shows up, often with
other shinies nearby.

1. Play to Birch's bag and **save** in front of it.
2. PokeTimerPlus: *Target frame* = the starter's advance, *Calibration* 0 (a new kind of encounter has a new delay).
3. Soft reset and press PokeTimerPlus's **Start** together, skip the intro, choose your starter and wait on **YES**.
4. Press A on the last beep, then read the starter's stats and nature in battle.

## 5. Which advance did you hit? {#adjust}

Static Generator: *Initial Advances* = target − 1000, *Max Advances* 2000, *Shiny* Any, [**IV Calculator**](/pokeguideplus/iv-calculator/) with level 5
and the stats, **Generate**. Level 5 stats match several advances: take the one close to your target (the next match
is usually minutes away, and the gender helps). *Frame hit*, **Update**, try again.

Once you have the shiny, these IDs are yours for every Ruby or Sapphire guide.
