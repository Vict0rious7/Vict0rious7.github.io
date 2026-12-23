---
description: Shiny legendaries, gifts and overworld Pokémon in Pokémon Ruby and Sapphire (dry battery) with PokeFinderPlus and PokeTimerPlus.
status: established
facts:
  You need: A dry battery, your TID and SID in a Ruby/Sapphire profile, a free party slot, Poké Balls (a Master Ball helps), a few Rare Candies (optional)
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.3.2
checked: 2026-12-23
---

Legendaries, gifts, fossils, Kecleon, Voltorb and Electrode: everything generated when you talk to it, step onto it or
receive it. The roaming Latios and Latias have [their own guide](/pokeguideplus/rs/roamers/).

## 1. Pick a target {#target}

**Gen 3 → Static**, Generator, with your Ruby/Sapphire profile (Dead Battery ticked):

1. *Seed* **5A0**, *Initial Advances* 0, *Max Advances* 100000, *Offset* 0, *Method* **Method 1**.
2. *Category*, *Pokemon*, filters (*Shiny* Star/Square, nature, IVs). **Generate.** Your starter's shiny advance
   works here too.

## 2. Where to save {#save}

In front of the Pokémon or the person who gives it, with a free party slot. Exceptions:

| Pokémon | Save |
|---|---|
| Kyogre, Groudon | One step before the tile that starts the scene; the step makes your Orb glow, and that text box is your final press |
| Lileep, Anorith | Give the fossil, leave and come back, save in front of the scientist |
| Castform | Have a **full party** when you beat the team at the Weather Institute: the scientist then keeps Castform for you. Come back with five Pokémon and save in front of him |

The final press of each encounter is in the [reference](/pokeguideplus/rs/reference/#final-press).

## 3. The attempt {#attempt}

PokeTimerPlus: **GB / GBA**, RNG **RSE Static**, *Target frame* = your advance, *Calibration* **-1710** for the first
try (see [Starting values](/pokeguideplus/timers-and-calibration/#starting-values)).

1. Soft reset and press PokeTimerPlus's **Start** at the same moment (or reset on the [pre-timer](/pokeguideplus/timers-and-calibration/#pre-timer)'s last beep, if you turned it on). Load your
   save.
2. With text: stop on the last text box. Without text: wait in the Start menu (it freezes the people around you),
   close it with B a couple of beeps before the end.
3. Press A on the last beep.

## 4. Which advance did you hit? {#adjust}

Static Generator: *Initial Advances* = target − 1000, *Max Advances* 2000, *Shiny* Any, [**IV Calculator**](/pokeguideplus/iv-calculator/) (level and
stats; Rare Candies narrow it down and come back when you reset), **Generate**. Type the closest match in
*Frame hit*, **Update**, and go again.
