---
description: Pokémon RNG terms used across games and generations - seed, advance, frame, delay, calibration, TID, SID, TSV, PSV, PID, IVs, DVs, method, Synchronize.
toc: true
checked: 2026-12-06
---

Terms used in several games. A term that belongs to one game is explained in that game's guides.

## The RNG {#the-rng}

### RNG {#rng}

The game's random number generator. It is a formula that turns one number into the next, so it is not random at all:
know where it started and how far it has gone, and you know what the game will pick next.

### RNG manipulation {#rng-manipulation}

Choosing the moment of a button press so the game reads the RNG exactly where you want. On retail this is done with a
[timer](#timer) and a tool that tells you which moment to aim for.

### Seed {#seed}

The number the RNG starts from. Each generation sets it its own way: from the moment you leave the title screen
(FireRed and LeafGreen), from the internal clock (Ruby and Sapphire, or a fixed seed when the battery is dry), always
the same (Emerald), from the date, time and [delay](#delay) (Gen 4), from the date, time and console-specific values
(Gen 5), or when the game starts (Gen 6).

### Advance {#advance}

One step of the RNG from the seed. A target is "advance 1,234". Older tools say *frame*, because in Gen 3 the RNG
usually moves once per [frame](#frame).

### Frame {#frame}

One screen refresh, about 1/60 of a second. A frame-exact press has a window of about 17 milliseconds, which is why
guides use a beeping timer rather than counting.

### Delay {#delay}

In Gen 4 and Gen 5 timers, the wait (in frames) that goes into the seed. You aim for a delay the same way you aim for
an advance.

### Target {#target}

The seed and advance that give the Pokémon you want.

## Timing {#timing}

### Timer {#timer}

An app that counts down to your presses and beeps: you press on the last beep. [PokeTimerPlus](/poketimerplus/) has
timers for every console these guides cover.

### Calibration {#calibration}

Measuring how far your presses land from where you aimed, then moving the timer to cancel it. Every setup has its own
lag (console, screen, reactions), so guides never give a final timer value: they show how to find yours.

### Hit and miss {#hit}

A hit lands on the target. A miss still tells you which seed or advance you got instead, which is what calibration
works from: note it every time.

## Your trainer {#trainer}

### TID and SID {#tid-sid}

Trainer ID and Secret ID: two numbers from 0 to 65,535 fixed when you start a new game. The TID is on your trainer
card; the SID is hidden. Together they decide which Pokémon are shiny for you (Gen 3 onwards).

### TSV {#tsv}

Trainer Shiny Value, a short form of TID and SID: `(TID xor SID) >> 3` in Gens 3 to 5, `>> 4` in Gens 6 and 7. A
Pokémon is shiny for you when its [PSV](#psv) equals your TSV. Tools ask for it in your profile.

### PSV {#psv}

The same short form for a Pokémon: the two halves of its [PID](#pid) xored and shifted the same way. Eggs have one too
(sometimes called ESV).

## The Pokémon {#pokemon}

### PID {#pid}

A Pokémon's hidden 32-bit personality value (Gen 3 onwards). It decides gender, ability and shininess, and the nature
in most games.

### Shiny {#shiny}

From Gen 3, a Pokémon is shiny when `TID xor SID xor (PID high half) xor (PID low half)` is below 8 (Gens 3 to 5) or 16
(Gen 6 onwards). In Gen 2 there is no PID: shininess comes from the [DVs](#dvs).

### IVs {#ivs}

Individual values, 0 to 31 per stat (Gen 3 onwards), fixed when the Pokémon is made. You work them out from its stats,
which is how a caught Pokémon tells you which seed or advance you hit (see [IV Calculator](/pokeguideplus/iv-calculator/)).

### DVs {#dvs}

The Gen 1 and 2 version of IVs: 0 to 15 for Attack, Defense, Speed and Special (HP follows from them). A Gen 2
Pokémon is shiny when its Defense, Speed and Special DVs are 10 and its Attack DV is 2, 3, 6, 7, 10, 11, 14 or 15.

### Nature {#nature}

One of 25 natures, raising one stat and lowering another. Part of what you target, and the quickest check after an
attempt.

### Method {#method}

The pattern a game follows to turn RNG calls into a Pokémon (Method 1, H-1, J, K…). PokeFinderPlus picks it from the
game and encounter; a guide says when you have to choose.

### Held and Pickup {#held-pickup}

The two moments that decide an egg. **Held** is the step on which the Day Care makes it; **Pickup** is when you take it.
In Emerald and Gen 4, Held decides shininess, nature, gender and ability, and Pickup the IVs. In Ruby, Sapphire,
FireRed and LeafGreen, shininess and nature need both.

### Synchronize {#synchronize}

A lead Pokémon's ability that can pass its nature to wild Pokémon. It changes which advances give the nature you want,
so tell the tool whether you use it.

## Consoles {#consoles}

### Retail {#retail}

The game and console as sold. Every guide here is written for retail.

### Virtual Console {#vc}

Nintendo's re-releases of Game Boy and Game Boy Color games on the 3DS. The game runs in Nintendo's own emulator on
the console, so its timing follows that emulator, not a real Game Boy. The [shiny Celebi guide](/pokeguideplus/crystal-vc/shiny-celebi/) times
Crystal from the Virtual Console's Reset.
