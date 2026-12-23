---
description: Shiny wild Pokémon in Pokémon Emerald (grass, caves, surfing, diving) with Sweet Scent, PokeFinderPlus and PokeTimerPlus.
status: established
facts:
  You need: Your TID and SID, a Pokémon that knows Sweet Scent, Poké Balls (a Master Ball speeds up calibration), a few Rare Candies (optional)
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.3.2
checked: 2026-12-23
---

Same rhythm as a static encounter, but the press is **Sweet Scent** from the party menu, and the advance decides the
species as well as the shiny. Covers grass, caves, surfing and diving. [Rock Smash](/pokeguideplus/emerald/rock-smash/) has its own guide;
the Safari Zone needs the [Battle Record](/pokeguideplus/emerald/safari-zone/).

The earliest Sweet Scent users are in the [Emerald reference](/pokeguideplus/emerald/reference/#sweet-scent).

## 1. Pick a target {#target}

In PokeFinderPlus: **Gen 3 → Wild**, Generator tab, with your Emerald profile.

1. *Seed* **0**, *Initial Advances* 0, *Max Advances* 100000, *Offset* 0.
2. *Method* **Wild 2** if your lead has no special ability. The lead decides the method in Emerald: an egg in front
   gives mostly Wild 1, Synchronize and similar abilities can give any of the three.
3. *Lead*: None, or your lead's ability (Synchronize, Cute Charm, Magnet Pull, Static…).
4. *Encounter* (Grass, Surfing…), *Location*, then the *Pokémon*.
5. Filters: *Shiny* Star/Square, nature and IVs. **Generate.**

Wild targets differ from one save to another, so also look at the list without a species: another shiny nearby may
suit you.

## 2. The attempt {#attempt}

Save **anywhere** in the area, with the Sweet Scent user in your party.

PokeTimerPlus: **GB / GBA**, RNG **RSE Wild**, *Target frame* = your advance, *Calibration* **-4440** for the first
try (see [Starting values](/pokeguideplus/timers-and-calibration/#starting-values)).

1. Soft reset and press PokeTimerPlus's **Start** at the same moment (or reset on the [pre-timer](/pokeguideplus/timers-and-calibration/#pre-timer)'s last beep, if you turned it on).
2. Load your save, open the Start menu (it freezes the people around you), go to **Pokémon**, pick the Sweet Scent
   user and point at **Sweet Scent**.
3. Press A on the last beep.

## 3. Which advance did you hit? {#adjust}

Catch it, even if it's the wrong species: its stats tell you where you landed.

1. In the Wild Generator: *Method* **All wild methods**, *Pokémon* = what you caught, *Shiny* Any,
   *Initial Advances* = target − 1000, *Max Advances* 2000.
2. [**IV Calculator**](/pokeguideplus/iv-calculator/): level and stats (Rare Candies narrow it down).
3. **Generate.** The method column tells you which method you hit; the advance goes into PokeTimerPlus's *Frame hit*.
   **Update** and go again.

If two results fit equally, take the one closer to your target, or level the Pokémon up once more to split them.
