---
description: Breed a shiny egg in Pokémon HeartGold and SoulSilver by RNG manipulation - one seed, one step at the Day Care - checked with the roamers and Irwin's calls, with PokeFinderPlus and PokeTimerPlus.
status: retail-author
facts:
  You need: Your TID and SID in a PokeFinderPlus profile, two Pokémon that can breed, Juggler Irwin's phone number, Max Repels, a free party slot, a Pokémon with Flame Body or Magma Armor (optional, hatches faster)
  Time: One evening for the first egg; the same seed then works for every species
toc: true
credit: "Method: Smogon's [Gen 4 RNG guide](https://www.smogon.com/ingame/rng/dpphgss_rng_part3); the Day Care's timing is from the game's code (pret's HeartGold decompilation)."
written_for: PokeFinderPlus 4.4.2-plus.3 and PokeTimerPlus 0.3.2
checked: 2026-12-23
---

HeartGold and SoulSilver are the easiest Gen 4 games to breed a shiny in. You save one step before the Day Care checks
for an egg, hit a seed, and take that step. No frame-perfect press, and nothing to count.

| Moment | What it sets | Which RNG |
|---|---|---|
| **Held**: the step that makes the egg | **Shiny**, nature, gender, ability | The *egg RNG*: moved by eggs and little else |
| **Pickup**: taking the egg from the man | The **IVs** | The main RNG, as in the [static guide](/pokeguideplus/hgss/static/) |

Both start from the seed you hit when you load the save. Walking, roamers and calls to Irwin **don't move the egg RNG**.
So you pick a seed that is shiny on **Held advance 0**: the first egg made after loading.

## 1. Find a seed {#target}

**Gen 4 → Eggs**, **Searcher** tab, with your HeartGold or SoulSilver profile.

1. *Held Advances* **0** and **0**. *Pickup Advances* 0 and 0 (the IVs come later). *Delay* 600 to 1200.
2. **Settings:** the *Egg Specie* and the *Compatibility* the Day-Care Man gave. Tick *Masuda* if your parents come from
   games in different languages: about five times more seeds are shiny.
3. **Filters:** *Shiny* Star/Square, and a nature, gender or ability if you like. Leave the IVs open.
4. **Search**, pick a result, right-click → **Generate times for seed**, and pick a date and time.

**One seed serves every species.** Shininess and nature don't depend on the species, so once you've hit a seed, keep its
date, time and delay for your next eggs (a Masuda pair needs a Masuda seed).

## 2. Save one step before the egg {#prepare}

The Day Care checks for an egg on the **255th step** after you leave the **second** parent, then every 256 steps.

1. Leave both parents, without an Everstone (it uses extra advances and changes the result).
2. Use a **Max Repel** at once and walk until it wears off: 250 steps. Take **4 more** (254).
3. Save there, facing a free tile, on Route 34 or in the Day Care. If Pokémon are roaming, note their routes on the
   Pokégear's map first.

The check doesn't always make an egg:

| Parents | Chance at each check |
|---|---|
| Same species, different Trainer ID | 70 % |
| Same species, same Trainer ID | 50 % |
| Different species, or a Ditto, different Trainer ID | 50 % |
| Different species, or a Ditto, same Trainer ID | 20 % |

A failed check costs nothing: the shiny stays on the next one. A Ditto traded from another game saves you a lot of walking.

## 3. Hit the seed {#seed}

As in the [static guide](/pokeguideplus/hgss/static/#seed): PokeTimerPlus **DS**, RNG **HGSS Static**, *Target delay*
and *Target second* from Seed to Time, and A on **Continue** on the last beep.

Then [check the seed](/pokeguideplus/hgss/static/#check), **without taking a step**: the roamers' routes on the
Pokégear's map, then calls to **Irwin**. Two calls after the roamers are nearly always enough. Wrong seed: *Delay hit*,
**Update**, reset.

- Call **Irwin only**. Calls to ordinary trainers move the egg RNG.
- Be done within **ten minutes** of loading: after that the game rolls for an incoming call, which moves the egg RNG. If
  you loaded less than ten minutes after saving, the time in between counts too.

## 4. Take the step {#held}

1. On the right seed, take **one step**. If the Day-Care Man has an egg, take it.
2. No egg? The check failed. Walk **256 more steps**, and again until he has one. You don't need to reset or hit the seed
   again.
3. Hatch it. Any IVs are fine with you: you're done, it's shiny.

Hatched something that isn't shiny? Reset, check the seed more carefully, and check your TID, SID and the *Masuda* box.

### Held advances above 0 {#held-above}

A result on Held advance 1, 2, 3… works too, if you spend the advances before it:

- each **egg** the man makes and you refuse uses **1**;
- each call to **Youngster Joey** uses **2** (Smogon).

Advance 0 is simpler: change the date or the delay range before you look higher.

## 5. Choosing the IVs {#pickup}

Shininess and nature are now fixed in the egg the man is holding, so you can hit another seed for the IVs.

1. Before you take the egg, **save in front of the Day-Care Man**. (Not sure the egg is shiny? Take it and hatch it first,
   then reset to this save.)
2. Eggs **Searcher**: *Held Advances* 0 and 0 with **no** Shiny or nature filter, *Pickup Advances* 10 to 30, your IVs in
   the filters. In **Settings**, both parents' exact IVs (*Parent A* is the one you left first).
3. Hit that seed, check it, and call Irwin until the answer just **before** your *Pickup* advance (*Call* column in the
   **Generator**). Close the Pokégear and take the egg at once: people walking on the route move this RNG.
4. Hatch it. If the IVs are off by an advance or two, make one or two calls more or fewer next time.

An egg takes three different IVs from its parents. PokeFinderPlus doesn't count Power items: don't let the parents hold
any.

## When it goes wrong {#problems}

- **You lost count of the steps:** no harm, as long as the man has no egg when you save. After loading, walk until he has
  one: the first egg is still Held advance 0.
- **He already had an egg before you saved:** that egg is fixed. Take both parents back, leave them again and restart the
  254 steps.
- **Not shiny on the right seed:** something used the egg RNG before the step. Usual causes: a phone call other than
  Irwin's, more than ten minutes in the game, an Everstone, or rain or snow on the map where you saved.
- **The calls don't match any row:** see the [static guide](/pokeguideplus/hgss/static/#problems).
