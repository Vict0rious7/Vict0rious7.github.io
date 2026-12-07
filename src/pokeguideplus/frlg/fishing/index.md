---
description: Shiny Pokémon from the Old, Good and Super Rod in FireRed and LeafGreen by RNG manipulation, with PokeFinderPlus's initial seeds and PokeTimerPlus.
status: method-proven
facts:
  You need: Your TID and SID, the rod for your target registered to Select, a free party slot, Poké Balls (a Master Ball helps), a few Rare Candies (optional)
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.2.0
checked: 2026-12-06
---

Fishing is the [wild guide](/pokeguideplus/frlg/wild/) with two complications: a cast doesn't always hook something,
and each extra cast moves the RNG. The levels are also spread wide, which makes a miss harder to identify.

Fishing has species you can't find otherwise: Goldeen, Horsea, Poliwag and Krabby in both games, Shellder and
Qwilfish in FireRed, Staryu and Remoraid in LeafGreen, and rare slots like Grimer in Celadon City's pond.

## 1. Pick a target {#target}

**Gen 3 → Wild**, Searcher, as in the [wild guide](/pokeguideplus/frlg/wild/#target) with *Encounter* **Old Rod**,
**Good Rod** or **Super Rod** and the *Location* of your water. The slot odds are 40, 40, 15, 4 and 1 %: the rarest
fish may need *Any* settings or a longer wait.

## 2. Prepare the spot {#prepare}

Register the rod to **Select** (Bag → Key Items). Pick up any item ball in the area: visible items move the RNG while
you stand there. Stand facing the water and save.

## 3. The attempt {#attempt}

Right-click your result → **Calibrate in Generator**. PokeTimerPlus: **FRLG Wild**, *Seed time* and *Target advance*
from the result.

1. Power on and press **Start** at the same moment; let the intro play.
2. Hold your *Seed Button* at the title screen on the first countdown's last beep.
3. Load your save, mash B through the recap, press **Select** to cast.
4. When the dots end:
    - **"A POKéMON's on the hook!"**: wait on that box and press A on the last beep.
    - **"Not even a nibble…"**: switch off and start again. A second cast adds its own advances and spoils the
      calibration.

## 4. Which seed and advance did you hit? {#adjust}

As in the [wild guide](/pokeguideplus/frlg/wild/#adjust): Generator with *Method* All wild methods, *Encounter* your
rod, the species you caught, [**IV Calculator**](/pokeguideplus/iv-calculator/). Fishing levels vary inside a slot, so the level narrows less than
usual: Rare Candies help. Type the seed time and advance in the two *Hit* fields, **Update**.

Use only first-cast catches to calibrate the advance. A catch on a later cast still tells you which **seed** you hit:
you may update the seed part from it and leave the advance *Hit* empty.
