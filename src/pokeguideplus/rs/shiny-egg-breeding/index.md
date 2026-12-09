---
description: Breed a shiny egg in Pokémon Ruby and Sapphire (dry battery) by RNG manipulation, with PokeFinderPlus's Gen 3 Eggs window and PokeTimerPlus's RS Egg timer, saved in front of the Day-Care Man.
status: established
facts:
  You need: A dry battery, your TID and SID in a Ruby/Sapphire profile, both parents' exact IVs, a free party slot, a Pokémon with Flame Body or Magma Armor (optional, hatches faster)
  Time: An evening or two per egg
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.2.0
checked: 2026-12-09
---

Eggs work as in [FireRed and LeafGreen](/pokeguideplus/frlg/shiny-egg-breeding/#how), with one thing easier: on a
dry battery the seed is always **5A0**, so both presses are only an advance to hit. Do the
[static guide](/pokeguideplus/rs/static/) first.

| Moment | Press | What it sets |
|---|---|---|
| **Held** | The 255th step after you leave the second parent | The PID's lower half: **gender** and **ability** |
| **Pickup** | The A that closes **"Take good care of it."** after you take the egg (not YES) | The PID's upper half, and the **IVs** |

Shininess and nature need both halves. Held is done once and saved; you retry Pickup until the egg is shiny. Eggs
always hatch in a Poké Ball, and the Everstone doesn't pass the nature down in Ruby and Sapphire.

## 1. Before you start {#before}

- **Exact IVs of both parents**: from your RNG result, or the [IV Calculator](/pokeguideplus/iv-calculator/) with Rare
  Candies until each stat has one value.
- Leave both parents at the **Route 117** Day-Care and note what the Day-Care Man says about them.

## 2. Pick the target {#target}

PokeFinderPlus: **Gen 3 → Eggs**, tab **RS/FRLG**, with your Ruby/Sapphire profile (Dead Battery ticked: both seeds
become **5A0**).

1. **Settings:** *Parent A* and *Parent B* IVs, *Egg Specie*, the *Compatibility* the Day-Care Man gave.
2. *Held Advances* and *Pickup Advances*: ranges you can wait for (a minute is about 3,600). *Method* Normal.
3. Filter **Shiny** (and a nature or IVs if you want). **Generate**, and pick a row: its Held and Pickup advances.

PokeTimerPlus: **GB / GBA**, RNG **RS Egg**. Its **Held** and **Pickup** sections each have a *Target frame*, a
*Calibration* and a *Frame hit*. Start both calibrations from your static one.

## 3. Held, and the save {#held}

1. Deposit both parents, use a **Max Repel** at once, and walk **inside the Day-Care building** until it wears off:
   that's 250 steps. Take **4 more** (254), then save, still inside. Your next step is the 255th, the one that can make
   the egg.
   When you save, **face a free tile**, and walk that step without holding B: a press in another direction only turns you,
   a press into a wall counts no step, and running makes the egg 8 frames sooner than walking.
2. PokeTimerPlus **Held**: the Held advance. Soft reset as in the [static guide](/pokeguideplus/rs/static/#attempt),
   load your save, and take that step (inside the building) on the last beep.
3. Walk up to the Day-Care Man **without talking to him** and **save in front of him**. This save keeps your Held.

## 4. Pickup {#pickup}

1. PokeTimerPlus **Pickup**: the Pickup advance.
2. Soft reset, load the save and talk to the Day-Care Man. Answer **YES**, press A through "received the EGG", and stop
   on **"Take good care of it."** Press A on that box on the last beep.
3. Hatch the egg **without saving**. If it's shiny, save. If not, look it up and reset: the save is still in front of
   the Day-Care Man.

## 5. Which Held and Pickup did you hit? {#adjust}

1. Read the hatched Pokémon's nature, gender and stats (a Rare Candy or two narrows its IVs; they come back when you
   reset).
2. Eggs window: Held and Pickup ranges a few hundred advances around your targets, the nature and IVs as filters, no
   shiny filter. Try each *Method* (Normal, Split, Alternate, Mixed): the game picks one at random.
3. The matching row gives the **Held** advance in your save for good, and the **Pickup** advance you hit.
4. If that Held isn't your target, search again with *Held Advances* set to it and **Shiny**, and pick the nearest
   Pickup row.
5. Type the Pickup advance you hit in **Pickup**'s *Frame hit*, press **Update**, and do [Pickup](#pickup) again.

Every egg from the same save has the same gender and ability. If one doesn't, the Held you found was wrong; look it
up again with both eggs.

## When it goes wrong {#problems}

- **No row matches:** check the parents' IVs and the *Compatibility*, widen both ranges, try every *Method*.
- **He has no egg for you:** the Held step missed the egg. Start again from [Held](#held).
- **One save, one shiny.** For another shiny egg, take both parents back and leave them again (the step count starts
  over), then start from [Held](#held).

Both presses are also in the [reference](/pokeguideplus/rs/reference/#daycare).
