---
description: How RNG manipulation works in Pokémon Black, White, Black 2 and White 2 - the boot-time seed, the one-second window, the two RNGs - and the order to follow the Gen 5 guides in.
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.2.0
checked: 2026-12-30
---

Gen 5 is one of the friendliest generations to manipulate: once your console is calibrated, most targets only need you
to start the game in the right **second**, a window 30 to 60 times wider than the frame-perfect presses of Gens 3 and 4.

## The seed {#seed}

When you start the game from the console's menu, Black, White, Black 2 and White 2 build their seed from:

- the console's **date and time**, to the second;
- the **buttons held** while the game starts;
- the console's **MAC address**;
- four values tied to your **cartridge and console** together: *VCount*, *Timer0*, *GxStat* and *VFrame*.

You find the last four once, by [calibrating](/pokeguideplus/bw/calibration/). After that, PokeFinderPlus tells you a
date, a time and the buttons to hold, and PokeTimerPlus tells you when to start the game.

*Timer0* is the one value that isn't fixed: each boot picks one of a few neighbouring values. Black and White have two;
Black 2 and White 2 usually have six to eight, one or two of them much more common. You aim for your most common one,
so some attempts miss even when you did everything right.

Calibration belongs to one **cartridge in one console**: another console, or another cartridge, needs its own. Your
save doesn't matter. Original cartridges only: copies and other ways of playing the game boot differently.

## Two RNGs {#two-rngs}

Gen 5 runs two separate RNGs from the seed:

- The **PID RNG** decides the Pokémon's personality (nature, ability, gender, shininess), the encounter slot and held
  item. It also moves people who walk at random, weather, the starting position of the save clock's needle and
  Chatot's Chatter pitch. These are your ways to see and move it.
- The **IV RNG** decides IVs (and Hidden Power), plus everything random inside battles. There's no easy way to move it
  on purpose, so searches use **IV advance 0**.

Unlike Gen 3, the PID RNG doesn't move on its own every frame: only when something random happens. That's why you can
count it forward by hand with **Chatot** (each Chatter heard is one advance) or by saving the game. Loading on a
[later date than your last save](/pokeguideplus/bw/noise/#new-day) also uses one.

The **C-Gear** moves both RNGs: always turn it off when the game asks, during an RNG attempt.

## The order {#order}

1. [Calibration](/pokeguideplus/bw/calibration/): required before anything else.
2. [Trainer ID and Secret ID](/pokeguideplus/bw/tid-sid/): needed for shinies. In Gen 5 the SID can't be deduced from a
   shiny, so the usual way is a new save with IDs you choose.
3. The starter: [Black and White](/pokeguideplus/bw/bw-starter/) or [Black 2 and White 2](/pokeguideplus/bw/b2w2-starter/).
4. [Static encounters](/pokeguideplus/bw/static/): legendaries, gifts, fossils.
5. [Shiny Tornadus and Thundurus](/pokeguideplus/bw/roamers/) (Black and White): after the League.
6. [RNG noise](/pokeguideplus/bw/noise/): people who walk around and weather, and how to deal with them.

New to RNG? Read [Getting started](/pokeguideplus/getting-started/) and
[Timers and calibration](/pokeguideplus/timers-and-calibration/) first.
