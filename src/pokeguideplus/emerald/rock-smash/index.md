---
description: Shiny Nosepass, Shuckle, Geodude and Graveler from Rock Smash rocks in Pokémon Emerald, with PokeFinderPlus and PokeTimerPlus.
status: established
facts:
  You need: Your TID and SID, a Pokémon with Rock Smash, Poké Balls (a Master Ball helps), a few Rare Candies (optional)
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.3.2
checked: 2026-12-23
---

Four Pokémon come from rocks in Emerald, two of them nowhere else: **Nosepass** and **Shuckle**. The timing is that of
a [wild encounter](/pokeguideplus/emerald/wild/), with two differences: most advances give no Pokémon at all, which
makes the first calibration slower, and the rocks themselves move the RNG.

| Pokémon | Location in PokeFinderPlus |
|---|---|
| Nosepass | Granite Cave B2F |
| Shuckle | Safari Zone (north-east area) |
| Geodude | Every Rock Smash location except the Safari Zone |
| Graveler | Victory Road B1F |

## 1. Pick a target {#target}

**Gen 3 → Wild**, Generator: *Seed* 0, *Max Advances* 100000, *Method* Wild 2, *Encounter* **Rock Smash**,
*Location*, *Pokémon*, filters as usual.

Set *Lead* to your lead's ability if it has one that changes encounter slots (Synchronize, Cute Charm, Magnet Pull,
Static, Hustle, Vital Spirit, Pressure). Try a few leads: a target that doesn't exist with one lead may exist with
another.

## 2. Prepare the room {#prepare}

Smash **every rock except one**, including those off screen, and stand next to the last one. Rocks, Strength
boulders, Cut trees, visible items and invisible Kecleon count as people that turn at random and advance the RNG:
the fewer on screen, the steadier your timing. Save there.

## 3. The attempt {#attempt}

PokeTimerPlus: **GB / GBA**, RNG **RSE Wild** (Rock Smash has its own delay: don't save this calibration over your
Sweet Scent one), *Target frame* = your advance.

1. Soft reset and press PokeTimerPlus's **Start** at the same moment (or reset on the [pre-timer](/pokeguideplus/timers-and-calibration/#pre-timer)'s last beep, if you turned it on). Load your
   save.
2. Smash the rock and go through the text up to **"… used ROCK SMASH!"**.
3. Press A on the last beep.

## 4. No Pokémon? Find one first {#probe}

Most attempts end with an empty rock. You can't calibrate from nothing, so move the *Target frame* by a small amount
(1, 10, 50…) and try again until **any** Pokémon appears. Catch it.

## 5. Which advance did you hit? {#adjust}

As in the [wild guide](/pokeguideplus/emerald/wild/#adjust): Wild Generator with *Method* All wild methods, the
species you caught, *Initial Advances* = target − 1000, *Max Advances* 2000, [**IV Calculator**](/pokeguideplus/iv-calculator/), **Generate**. Put
that advance in *Frame hit* (relative to the target you just used), **Update**, and go back to your real target.
