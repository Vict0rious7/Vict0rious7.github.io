---
description: Breed a shiny egg in Pokémon Emerald by RNG manipulation, with PokeFinderPlus's Gen 3 Eggs window and PokeTimerPlus's Emerald Egg timer, calibrated once with Spinda eggs.
status: established
facts:
  You need: Your TID and SID in an Emerald profile, a Spinda and a parent it can breed with (calibration), Max Repels, a free party slot, a Pokémon with Flame Body or Magma Armor (optional, hatches faster)
  Time: An evening to calibrate with Spinda, then about an hour per shiny egg
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.2.0
checked: 2026-12-09
---

Emerald makes eggs differently from the other Gen 3 games: **the step that makes the egg decides its whole PID**, so
shininess, nature, gender and ability are all set on one step. Pickup only sets the IVs. Do the
[static guide](/pokeguideplus/emerald/static/) first.

| Moment | Press | What it sets |
|---|---|---|
| **Held** | The 255th step after you leave the second parent, then every 256 steps | The whole PID: **shiny**, nature, gender, ability |
| **Pickup** | The A that closes **"Take good care of it."** after you take the egg (not YES) | The **IVs** |

Both presses are also in the [reference](/pokeguideplus/emerald/reference/#daycare). In Emerald, a parent holding an
**Everstone** passes its nature down half the time; eggs still hatch in a Poké Ball.

## How it's calibrated {#how}

Held's timer can't be checked from the IVs, since Pickup sets them. It is checked with **Spinda**: its spots are drawn
from its PID, so a hatched Spinda tells you exactly which Held advance you hit. You calibrate Held once with Spinda
eggs, then keep that calibration for every egg after it, of any species. PokeFinderPlus's *Calibration* follows your
save (the roaming Latios or Latias, the day): it's set below.

## 1. Set up PokeFinderPlus and PokeTimerPlus {#setup}

PokeFinderPlus: **Gen 3 → Eggs**, tab **Emerald**, with your Emerald profile.

- **Held Advances:** a range you can wait for (a minute is about 3,600). **Redraws:** 0 to 5.
- **Calibration:** **19** (4.4.2-plus.2 starts at 18: change it; 4.4.2-plus.3 and later start at 19), or **20** while
  Latios or Latias is roaming (released by the TV after the Elite Four, not yet caught or defeated). Add **1** if you
  made the save on an earlier day than today, by the game's clock.
- A **redraw** is opening and closing the Pokédex once after loading the save (START → POKéDEX → A, then
  B). Each one moves Held by 3 frames, so more redraws give more rows to pick from: a row's *Redraws* column says how
  many to do before the step.
- **Settings:** the *Egg Specie*, the *Compatibility* the Day-Care Man gave, and each parent's held item (for the
  Everstone).
- **Method:** Normal.

PokeTimerPlus: **GB / GBA**, RNG **Emerald Egg**. **Held** and **Pickup** each have a *Target frame*, a *Calibration*
and a *Frame hit*. Start both calibrations from your static one: **Pickup** stays calibrated like a static, **Held** is
corrected with Spinda below.

## 2. Calibrate Held with Spinda {#spinda}

1. Leave a **Spinda** at the Route 117 Day-Care with a parent it can breed with (a Ditto, or a Spinda of the other
   gender). Spinda lives on Route 113. In PokeFinderPlus, *Egg Specie* Spinda.
2. Right after leaving the second parent, use a **Max Repel** and walk **inside the Day-Care building** until it wears
   off: that's 250 steps. Take **4 more** (254) and save, still inside.
   When you save, make sure you are **facing a free tile**.
3. Generate the Held list and pick any row: its *Advance*. PokeTimerPlus **Held**: that advance. Be ready to open and
   close the Pokédex as many times as the row's *Redraws* before the step.
4. Soft reset as in the [static guide](/pokeguideplus/emerald/static/#attempt), skip the intro and the title screen
   at once and load your save. Open and close the Pokédex as many times as the row's *Redraws*, then take one step
   inside the building on the last beep.
5. Take the egg from the Day-Care Man (no timing) and hatch it.
6. Find its PID with PokeFinderPlus's **Spinda Painter** (**Gen 3 Tools**): drag the four spots until they match your
   Spinda, and read the PID. Look for that PID in the Held list: its row is the advance you hit.
7. Type it in **Held**'s *Frame hit* and press **Update**. Reset and do it again until you hit your target, then keep
   that calibration.

## 3. The shiny egg {#held}

1. Leave the real parents (taking the Spinda pair back resets the step count). Max Repel, 250 + 4 steps inside the
   Day-Care building, and save facing a free tile.
2. In the Held list, filter **Shiny** (and a nature, gender or ability) and pick a row. PokeTimerPlus **Held**: its
   advance.
3. Soft reset, skip the intro and the title screen at once, and load. Open and close the Pokédex as many times as the row's *Redraws* (before the last beep), then
   take the step on the last beep.

What's next depends on the IVs:

- **Any IVs are fine:** take the egg (no timing) and hatch it. If it's shiny, save. If not, reset: your save is still
  before the step.
- **You want chosen IVs too:** walk up to the Day-Care Man **without talking to him** and **save in front of him**, then
  take the egg and hatch it. If it's shiny, reset and do [Pickup](#pickup). If not, this save is spent: take both
  parents back, leave them again and start over from step 1.

## 4. Pickup: choosing the IVs {#pickup}

Only once your save in front of the Day-Care Man has a shiny egg waiting.

1. In the Eggs window, the **Pickup** list: the parents' exact IVs in *Settings* (from your RNG result or the
   [IV Calculator](/pokeguideplus/iv-calculator/)), a *Pickup Advances* range, the IVs you want as filters. Pick a row.
2. PokeTimerPlus **Pickup**: its advance.
3. Soft reset, load and talk to the Day-Care Man. Answer **YES**, press A through "received the EGG", and stop on
   **"Take good care of it."** Press A on that box on the last beep.
4. Hatch the egg. If the IVs are right, save. If not, look up which Pickup advance you hit, type it in **Pickup**'s
   *Frame hit*, press **Update**, and reset.

## When it goes wrong {#problems}

- **No Spinda row matches:** check *Calibration* first (19, 20 with Latios or Latias roaming, 1 more for a save from
  an earlier day), then try 1 more. Widen *Held Advances* and *Redraws*, check the *Compatibility*, and count your
  Pokédex openings between loading the save and the step: each one is a redraw. Other menu screens (Pokémon, Bag…)
  count as redraws too, so don't open them.
- **Calibration worked before and is now 1 off:** something in the save changed. Latios or Latias was released or
  caught, the save is from an earlier day, or a berry tree you watered became ripe since you saved (1 per tree). A
  title screen left up for more than a minute and a half replays the intro, which also adds 1.
- **He has no egg for you:** the step missed the egg (the Day-Care's roll failed). Reset and try again.
- **The shiny row came out not shiny, with Held calibrated:** your step was a frame or two off. Do the step the same
  way every time, and check the calibration with a Spinda egg again if it keeps
  happening.
