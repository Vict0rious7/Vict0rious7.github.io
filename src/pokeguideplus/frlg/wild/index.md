---
description: Shiny wild Pokémon in FireRed and LeafGreen (grass, caves, surfing) with Sweet Scent, PokeFinderPlus's initial seeds and PokeTimerPlus.
status: established
facts:
  You need: Your TID and SID, a Pokémon that knows Sweet Scent, a free party slot, Poké Balls (a Master Ball speeds up calibration), a few Rare Candies (optional)
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.3.2
checked: 2026-12-23
---

The [static](/pokeguideplus/frlg/static/) rhythm, but the final press is **Sweet Scent** from the party menu, which
starts a battle at once in grass, caves and on water. The advance decides the species as well as the shiny.

The earliest Sweet Scent users are in the [reference](/pokeguideplus/frlg/reference/#sweet-scent). Higher-level areas
are easier to calibrate in: low-level Pokémon give many look-alike results.

## 1. Pick a target {#target}

In PokeFinderPlus: **Gen 3 → Wild** with your FireRed/LeafGreen profile.

1. **FRLG initial seed** box: *Game*, *Console*, your save's *Sound* and *Button Mode* (or *Any*), *Seed Button* A,
   *Extra Button* None.
2. **Searcher** tab: *Method* **Wild 1**, *Encounter* (Grass or Surfing), *Location*, *Pokémon*, *Shiny* Star/Square,
   and a nature if you want one.
3. **Search.** Results are sorted by **Total Time**. Note the *Seed Time (ms)*, *Advances* and *Settings* of the one
   you take, and match the game's **SOUND** and **BUTTON MODE** to it.

Rare species sit in 1 % to 5 % slots, so they may have no short target with your settings: try *Any*, or accept a
longer wait.

A target's advance gives the same shiny in **every** area: on another route the same advance gives whichever species
sits in that encounter slot there.

## 2. The attempt {#attempt}

Save in the area, with the Sweet Scent user in your party. Right-click your result → **Calibrate in Generator**.

PokeTimerPlus: **GB / GBA**, RNG **FRLG Wild**, *Seed time* and *Target advance* from the result, and the
[starting values](/pokeguideplus/timers-and-calibration/#starting-values) for the two calibrations.

1. Power on and press **Start** at the same moment; let the intro play.
2. Hold your *Seed Button* at the title screen on the first countdown's last beep.
3. Load your save, mash B through the recap, open the Start menu → **Pokémon**, pick your Sweet Scent user and point
   at **Sweet Scent**.
4. Press A on the last beep.

## 3. Which seed and advance did you hit? {#adjust}

Catch it, even if it's the wrong species: its stats tell you where you landed.

1. Generator: *Method* **All wild methods**, *Pokémon* = what you caught, *Shiny* Any, [**IV Calculator**](/pokeguideplus/iv-calculator/) with level
   and stats, **Generate**.
2. Wild Pokémon in these games can come from method 1, 2 or 4: same nature and shininess, different IVs. The
   *Method* column shows which one you got; it is out of your hands.
3. Several results: level up with a Rare Candy and add the new stats; the encounter slot and level also rule some out.
4. Type the result's *Seed Time* and advance in PokeTimerPlus's two *Hit* fields, **Update**, and try again.

No result on any method: widen *Seed ±* to 50 and the advances by 1000 each way, and check the game's options.
Once you're within about 50 ms and 3 advances, narrow the window (*Seed ±* 10, 20 advances each way) and keep going
until both presses land.
