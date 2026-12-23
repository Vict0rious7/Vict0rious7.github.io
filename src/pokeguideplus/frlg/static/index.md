---
description: Shiny legendaries, gifts and Game Corner Pokémon in FireRed and LeafGreen by RNG manipulation on a GBA or DS, with PokeFinderPlus's initial seeds and PokeTimerPlus.
status: established
facts:
  You need: Your TID and SID ([starter guide](/pokeguideplus/frlg/starter-sid/)), a free party slot, Poké Balls (a Master Ball speeds up calibration), a few Rare Candies (optional)
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.3.2
checked: 2026-12-23
---

Static encounters are the Pokémon generated when you talk to them, step onto them or receive them: legendaries,
gifts, fossils, the Game Corner prizes, Snorlax, Electrode and the event Pokémon. Each attempt is the two-press
[attempt from the introduction](/pokeguideplus/frlg/introduction/#attempt).

## 1. Pick a target {#target}

In PokeFinderPlus: **Gen 3 → Static** with your FireRed/LeafGreen profile.

1. **FRLG initial seed** box: your *Game* and *Console*; *Sound*, *Button Mode* and *Seed Button* as your save is set,
   or *Any* to see more targets; *Extra Button* None.
2. **Searcher** tab: *Method* Method 1, *Category* and *Pokemon*, *Shiny* Star/Square, and the nature and IVs you
   want (narrow IVs make the search faster).
3. **Search.** Results are sorted by **Total Time**: the wait from switching on to the final press. A few minutes is
   fine; anything above about 5 makes calibrating slow.
4. Note the result's *Seed Time (ms)*, *Advances* and *Settings*.

If the *Settings* differ from your save's, change **SOUND** and **BUTTON MODE** in the game's options to match.

## 2. Where to save {#save}

Save **right in front** of the Pokémon or the person who gives it, with a free party slot, after setting the options
the target needs. Which press starts each encounter is in the
[FireRed/LeafGreen reference](/pokeguideplus/frlg/reference/#final-press).

| Pokémon | Save |
|---|---|
| Ho-Oh | One step before the tile where it appears: you press **Up**, not A |
| Articuno, Zapdos, Moltres | In front of them: the bird is made when you press A, before its cry |
| Lugia, Ho-Oh, Deoxys | In front of them: expect the first miss to be hundreds of advances off (long scene before the battle) |
| Fossils | After giving the fossil, leave and come back, then save in front of the scientist |
| Raikou, Entei, Suicune | They have [their own guide](/pokeguideplus/frlg/roamers/) |

## 3. The attempt {#attempt}

Right-click your result → **Calibrate in Generator**: the Generator fills the seed, its neighbours (*Seed ±*), the
settings and an advance window around your target. You'll look up each attempt there.

PokeTimerPlus: **GB / GBA**, RNG **FRLG Static**, *Seed time* and *Target advance* from the result, and the
[starting values](/pokeguideplus/timers-and-calibration/#starting-values) for the two calibrations.

1. Power on and press **Start** at the same moment; let the intro play.
2. Hold your *Seed Button* at the title screen on the first countdown's last beep.
3. Load your save, mash B through the recap, and get ready: **last text box** for gifts, facing the Pokémon for the
   others.
4. Press A (or Up) on the last beep.

## 4. Which seed and advance did you hit? {#adjust}

Catch it (or receive it) and read its nature and stats.

1. Generator: *Shiny* Any, [**IV Calculator**](/pokeguideplus/iv-calculator/) with the level and stats. A Rare Candy or two adds a row and narrows the
   IVs; they come back when you reset.
2. **Generate.** The result's *Initial Seed* and *Seed Time* tell you which seed you hit, its advance how far you got.
3. Type the seed time and the advance in PokeTimerPlus's two *Hit* fields, **Update**, and try again.

No result: check the game's options against the target's *Settings*, then widen *Seed ±* to 50 and the advances by
1000 each way. The first miss is usually far off on the advance: it measures this encounter's own delay. After that,
attempts land close.

Once you're within about 50 ms and 3 advances, adjust only when you keep landing on the same side. If you hit the
seed but miss the advance, change only the advance part; if the seed is off, every advance after it shifts too, so fix
the seed first.
