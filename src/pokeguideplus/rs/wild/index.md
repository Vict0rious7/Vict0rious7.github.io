---
description: Shiny wild Pokémon in Pokémon Ruby and Sapphire (dry battery) with Sweet Scent, PokeFinderPlus and PokeTimerPlus.
status: established
facts:
  You need: A dry battery, your TID and SID, a Pokémon with Sweet Scent, Poké Balls (a Master Ball helps), a few Rare Candies (optional)
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.3.2
checked: 2026-12-23
---

Grass, caves, surfing and diving, triggered with **Sweet Scent**. The earliest users are in the
[reference](/pokeguideplus/rs/reference/#sweet-scent).

## 1. Pick a target {#target}

**Gen 3 → Wild**, Generator, with your Ruby/Sapphire profile:

1. *Seed* **5A0**, *Initial Advances* 0, *Max Advances* 100000, *Offset* 0.
2. *Method* **Wild 1**: the most common in Ruby and Sapphire. You can't choose it (unlike Emerald, the lead doesn't
   decide), and Wild 2 or Wild 4 happen now and then.
3. *Lead*, *Encounter*, *Location*, *Pokémon*, filters. **Generate.** Look without a species too: other shinies may
   sit nearby.

## 2. The attempt {#attempt}

Save anywhere in the area with the Sweet Scent user in the party. PokeTimerPlus: **RSE Wild**,
*Target frame* = your advance, *Calibration* **-4440** for the first try (see [Starting values](/pokeguideplus/timers-and-calibration/#starting-values)).

1. Soft reset and press PokeTimerPlus's **Start** at the same moment (or reset on the [pre-timer](/pokeguideplus/timers-and-calibration/#pre-timer)'s last beep, if you turned it on). Load your
   save.
2. Start menu → Pokémon → your Sweet Scent user → point at **Sweet Scent**.
3. Press A on the last beep.

## 3. Which advance did you hit? {#adjust}

Catch it, whatever it is. Wild Generator: *Method* **All wild methods**, *Pokémon* = what you caught,
*Initial Advances* = target − 1000, *Max Advances* 2000, *Shiny* Any, [**IV Calculator**](/pokeguideplus/iv-calculator/), **Generate**.
Type the advance in *Frame hit*, **Update**, go again. A hit on Wild 2 or Wild 4 means the same timing would have been
right on Wild 1 another time: keep the advance, not the method.
