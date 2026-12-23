---
description: Shiny legendaries, gifts and overworld Pokémon in Pokémon Emerald by RNG manipulation on a GBA or DS, with PokeFinderPlus and PokeTimerPlus.
status: established
facts:
  You need: Your TID and SID ([starter guide](/pokeguideplus/emerald/starter/)), a free party slot, Poké Balls (a Master Ball speeds up calibration), a few Rare Candies (optional)
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.3.2
checked: 2026-12-23
---

Static encounters are every Pokémon that is generated when you talk to it, step onto it or receive it: legendaries,
gifts, fossils, Kecleon, Voltorb, Electrode, Sudowoodo and the event Pokémon.

## 1. Pick a target {#target}

In PokeFinderPlus: **Gen 3 → Static**, Generator tab, with your Emerald profile.

1. *Seed* **0**, *Initial Advances* 0, *Max Advances* 100000, *Offset* 0, *Method* **Method 1**.
2. *Category* and *Pokemon*: your target.
3. Filters: *Shiny* Star/Square, and the nature and IVs you want.
4. **Generate** and pick an advance above about 600.

100,000 advances is about 28 minutes of waiting. If nothing shows up, accept a worse nature or IVs. The shiny advance
you used for your starter works here too.

## 2. Where to save {#save}

Save **right in front** of the Pokémon (or the person who gives it), with a free party slot. A few need care:

| Pokémon | Save |
|---|---|
| Kyogre, Groudon, Ho-Oh | One step before the tile that starts the encounter: you press **Up**, not A |
| Lileep, Anorith | After giving the fossil, leave the building, come back and save in front of the scientist: the Pokémon is made when you receive it |
| Castform | It's given right after the Weather Institute battle; it only comes later if your party **and** PC are full |
| Roaming Latios / Latias | In your **bedroom**, before going downstairs: the TV cutscene starts as you leave and can't be paused until you choose the colour, which generates the roamer. Emerald fixed the roamer IV bug of the other Gen 3 games |

Which press starts each encounter is in the [Emerald reference](/pokeguideplus/emerald/reference/#final-press).

## 3. The attempt {#attempt}

PokeTimerPlus: **GB / GBA**, RNG **RSE Static**, *Target frame* = your advance, *Calibration* **-1710** for the first
try (see [Starting values](/pokeguideplus/timers-and-calibration/#starting-values)).

1. Soft reset and press PokeTimerPlus's **Start** at the same moment (or reset on the [pre-timer](/pokeguideplus/timers-and-calibration/#pre-timer)'s last beep, if you turned it on).
2. Load your save and get ready:
    - **With text** (gifts, "The startled Pokémon attacked!"): talk and stop on the **last text box**.
    - **Without text** (most legendaries): open the **Start menu**. It freezes the people around you, who would
      otherwise move the RNG.
3. Without text: close the menu with B a couple of beeps before the end.
4. Press **A** (or **Up**) on the last beep.

## 4. Which advance did you hit? {#adjust}

Catch it (or receive it) and read its stats and nature.

1. In the Static Generator: *Initial Advances* = target − 1000, *Max Advances* 2000, *Shiny* Any.
2. [**IV Calculator**](/pokeguideplus/iv-calculator/) in the filters: level and stats. A Rare Candy or two gives another row and narrower IVs; they come
   back when you reset.
3. **Generate.** One result is your hit. Several: the closest to your target is almost always the one. None: widen
   the range by 1000 each way.
4. In PokeTimerPlus, type it in *Frame hit*, **Update**, and go again.

The first miss is usually far off: it measures this encounter's own delay. After that, attempts land close.
