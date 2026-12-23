---
description: RNG manipulation in Emerald's Safari Zone and other places you can't reset in front of, using a Battle Record to bring the RNG back to a saved point. PokeFinderPlus and PokeTimerPlus.
status: established
facts:
  You need: Your TID and SID, the Frontier Pass (enter the Battle Frontier once), a Sweet Scent user, up to 3 Pokémon with Explosion or Self-Destruct (optional), Rare Candies (optional)
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.3.2
checked: 2026-12-23
---

Some places can't be reached in a steady number of advances after a reset: in the Safari Zone you walk through grass
and past moving people before you can Sweet Scent. Rare 1 % encounter slots also tend to sit very far away, sometimes
40 minutes or more.

The **Battle Record** solves both. A recorded battle stores the RNG's state at the start of that battle, so it can
replay it. Each time you **open the record, the RNG is set back to that state**. Wait for a far target once, record a
battle there, and every later attempt starts from the record instead of from 0.

## 1. Pick a target {#target}

**Gen 3 → Wild**, Generator: *Seed* 0, *Max Advances* 500000 (rare slots need it), *Method* Wild 2, *Encounter*,
*Location* (the Safari Zone has several areas, plus Surfing, Rock Smash and fishing), *Pokémon*, *Lead*, filters.
**Generate** and note the advance. Example: a shiny Heracross on advance 162,770, about 45 minutes after a reset.

## 2. Record a battle 2,000 advances before it {#record}

Aim the record **about 2,000 advances before** your target (here 160,770). It leaves room for the time between closing
the record and your Sweet Scent, and for a slightly late record.

1. Bring up to 3 Pokémon with Explosion or Self-Destruct: they end the battle fast.
2. **Save in front of the Battle Tower clerk** (Level 50 or Open Level).
3. PokeTimerPlus: **GB / GBA**, RNG **RSE Static**, *Target frame* 160,770.
4. Soft reset and press PokeTimerPlus's **Start** at the same moment (or reset on the [pre-timer](/pokeguideplus/timers-and-calibration/#pre-timer)'s last beep, if you turned it on). Load your
   save, talk to the clerk and go through the text until the opponent has
   spoken, **without starting the battle**. Then wait (do something else: it's a long one).
5. Press A to **start the battle on the last beep**. From here time no longer matters.
6. Finish the battle (win or lose; if you win, **Retire**). Say **YES** when the clerk offers to record it, then save.

## 3. Attempts from the record {#attempt}

Go to the area of your target with your Sweet Scent user.

PokeTimerPlus: **RSE Wild**, with the [pre-timer](/pokeguideplus/timers-and-calibration/#pre-timer) off, *Target frame* **2000** (the gap you left).

1. Frontier Pass → **Battle Record** → open your record.
2. Close it with B during the battle intro and press **Start** on PokeTimerPlus at the same time. Nothing advances the
   RNG until someone attacks, so there's no rush.
3. Open the party menu, point at Sweet Scent, press A on the last beep.

## 4. Which advance did you hit? {#adjust}

Catch it and read its stats.

1. Wild Generator: *Method* All wild methods, the species you caught, *Initial Advances* = your record's advance
   (160,770), *Max Advances* 4000, [**IV Calculator**](/pokeguideplus/iv-calculator/), **Generate**.
2. Subtract the record's advance from the result (162,652 − 160,770 = 1,882 if you were early), type that in
   *Frame hit* and **Update**.

The first miss is often hundreds of advances off: the record was not frame-perfect and Sweet Scent has its own delay.
Both are fixed now, so later attempts land close.

The record is **reusable**: as long as you keep it, every target within reach of it (other rare slots of the same
area, for instance) is a short wait away.
