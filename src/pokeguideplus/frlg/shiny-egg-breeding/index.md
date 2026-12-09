---
description: Breed a shiny egg in FireRed and LeafGreen on a GBA or DS by RNG manipulation, with PokeFinderPlus's Gen 3 Eggs window and PokeTimerPlus's FRLG Egg timer, in two sessions saved in front of the Day-Care Man.
status: established
facts:
  You need: Your TID and SID, both parents' exact IVs, access to the Four Island Day-Care, the Super Rod, a free party slot, a Pokémon with Flame Body or Magma Armor (optional, hatches faster)
  Time: An evening or two per egg
toc: true
written_for: PokeFinderPlus 4.4.2-plus.2 and PokeTimerPlus 0.2.0
checked: 2026-12-09
---

Do the [static guide](/pokeguideplus/frlg/static/) first: an egg is two of its attempts, on two boots. You need to be
able to hit a seed time already.

## How an egg is made {#how}

Two timed moments make the egg, and each sets half of its PID:

| Moment | What it is | What it sets |
|---|---|---|
| **Held** | The step on which the Day-Care makes the egg | The PID's lower half: **gender** and **ability** |
| **Pickup** | The A that closes "Take good care of it." after you take the egg | The PID's upper half, and the **IVs** (from the parents' IVs) |

Shininess and nature need both halves. But for almost any Held result, a few Pickup advances still give a shiny. So
Held doesn't have to be perfect: you save right after it, find out which Held you got, and aim Pickup at a shiny for
that one. Held is done once; you retry Pickup as many times as you need.

Both presses are also in the [reference](/pokeguideplus/frlg/reference/#daycare). Two things that don't work in FireRed
and LeafGreen: the Everstone doesn't pass the nature down (that starts with
Emerald), and eggs always hatch in a Poké Ball.

## 1. Before you start {#before}

- **Exact IVs of both parents.** The egg's IVs come from them. For a parent you RNG'd, its result in PokeFinderPlus
  gives them; otherwise use the [IV Calculator](/pokeguideplus/iv-calculator/) with Rare Candies until each stat has
  one value. A Ditto with known IVs pairs with every project.
- Leave both parents at the **Four Island** Day-Care, and check what the Day-Care Man says about them (it's the
  *Compatibility* in PokeFinderPlus).
- The **Super Rod**: a fished Pokémon tells you which seed you hit (step 3).

The four in-game trade Pokémon have fixed IVs, so they can be parents without any calculation:

| Pokémon | IVs (HP / Atk / Def / SpA / SpD / Spe) |
|---|---|
| Mr. Mime | 20 / 15 / 17 / 23 / 22 / 24 |
| Lickitung | 24 / 19 / 21 / 23 / 21 / 15 |
| Jynx | 18 / 17 / 18 / 25 / 21 / 22 |
| Farfetch'd | 20 / 25 / 21 / 15 / 20 / 24 |

## 2. Set up PokeFinderPlus and PokeTimerPlus {#setup}

PokeFinderPlus: **Gen 3 → Eggs**, tab **RS/FRLG**, with your FireRed/LeafGreen profile.

- **Settings:** *Parent A* and *Parent B* IVs, *Egg Specie*, and the *Compatibility* the Day-Care Man gave.
- **Seed (Held / Pickup):** the seeds you'll aim at. Use seeds you can already hit: the Wild or Static Generator
  shows each seed's *Seed Time* in its *Initial Seed* and *Seed Time* columns (with your FRLG initial seed box set and
  *Seed ±*).
- **Method:** Normal. When looking up an egg you hatched (step 5), try all four (Normal, Split, Alternate, Mixed):
  the game picks one at random.

PokeTimerPlus: **GB / GBA**, RNG **FRLG Egg**. It has two sections, **Held** and **Pickup**, each with a *Seed time*
and a *Target advance*, and their own calibrations:

- *Calibration* (ms): your seed calibration from the static guide, in both.
- *Calibration (advances)*: start with **−18** for Held and **−3** for Pickup. If you keep missing, try −17 or −19,
  and −2 or −4. Then let the *Hit* fields correct it.

## 3. Held, and the save {#held}

1. Deposit both parents, use a **Max Repel** at once, and walk **inside the Day-Care building** until it wears off:
   that's 250 steps. Take **4 more** (254), then save, still inside. Your next step is the 255th since you left the
   second parent, the one that can make the egg (and then every 256 steps after).
   When you save, **face a free tile**, and walk that step without holding B: a press in another direction only turns you,
   a press into a wall counts no step, and running makes the egg 8 frames sooner than walking.
2. In the Eggs window, pick a **Held** advance: any row, a short wait after loading. PokeTimerPlus **Held**: its seed
   time and advance.
3. Power on, hit the seed at the title screen, load your save, and take that step (inside the building) on the last
   beep.
4. Fish with the **Super Rod** next to the Day-Care and catch the first Pokémon. On Four Island the Super Rod only
   gives level 15–35 Pokémon, enough to tell the seeds apart; surfing works too but is mostly level 5–15 there.
5. Look it up as in the [wild guide](/pokeguideplus/frlg/wild/#adjust): Wild Generator, *Encounter* Super Rod,
   *Location* Four Island, your seed with *Seed ±*, and a wide advance range (about 3,600 advances a minute since you
   loaded; double it to be safe). Its *Initial Seed* is the Held seed you hit.
6. Walk up to the Day-Care Man **without talking to him**, and **save in front of him**.

This save keeps your Held for good. If you hit another seed than planned, that's fine: use the one you hit from now on.

## 4. Pickup {#pickup}

1. In the Eggs window: *Seed (Held / Pickup)* = the Held seed you hit and a Pickup seed you can hit; *Held Advances* =
   your Held target; a Pickup range; filter **Shiny** (and a nature if you want one). Pick a row.
2. PokeTimerPlus **Pickup**: its seed time and Pickup advance.
3. Power on, hit the seed, load the save and talk to the Day-Care Man. Answer **YES**, press A through "received the
   EGG", and stop on **"Take good care of it."** Press A on that box on the last beep: the egg is made on that press,
   not on YES.
4. Fish and catch a Pokémon again, and look it up: this time **knowing the Pickup seed is a must**, or the egg can't be
   looked up.
5. Hatch the egg **without saving**. A Pokémon with Flame Body or Magma Armor in the party halves the steps.

If it's shiny, save. If not, go to step 5 and reset: the save is still in front of the Day-Care Man.

## 5. Which Held and Pickup did you hit? {#adjust}

Read the hatched Pokémon's nature, gender and stats (a Rare Candy or two narrows its IVs; they come back when you
reset).

1. Eggs window: *Seed (Held / Pickup)* = the two seeds you confirmed, Held and Pickup ranges a few hundred advances
   around your targets, the nature and IVs as filters. Try each *Method*.
2. The row that matches gives the **Held** advance you really got (it's in your save for good) and the **Pickup**
   advance you hit.
3. New target: the same search with *Held Advances* set to that one Held advance, filter **Shiny**, and pick the
   nearest Pickup row.
4. PokeTimerPlus **Pickup**: type the Pickup advance you hit in its *Hit* field and press **Update**, then do
   [Pickup](#pickup) again.

Every egg from the same save has the same gender and ability: Held decides them. If one doesn't, the Held you found
was wrong; look it up again with both eggs.

## When it goes wrong {#problems}

- **No row matches:** check the parents' IVs and the *Compatibility*, widen both advance ranges, and try every
  *Method*.
- **He has no egg for you:** the Held step missed the egg. Start again from [Held](#held).
- **One save, one shiny.** For another shiny egg, take both parents back and leave them again (the step count starts
  over), then start from [Held](#held).
