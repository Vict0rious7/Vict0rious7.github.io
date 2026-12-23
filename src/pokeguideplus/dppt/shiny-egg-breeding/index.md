---
description: Breed a shiny egg in Pokémon Diamond, Pearl and Platinum by RNG manipulation, by counting coin flips on the Pokétch, with PokeFinderPlus and PokeTimerPlus.
status: established
facts:
  You need: Your TID and SID in a PokeFinderPlus profile, the Coin Flip Pokétch app, two Pokémon that can breed, a free party slot, a Pokémon with Flame Body or Magma Armor (optional, hatches faster)
  Time: One evening for the first egg
toc: true
credit: "Method: Smogon's [Gen 4 RNG guide](https://www.smogon.com/ingame/rng/dpphgss_rng_part3)."
written_for: PokeFinderPlus 4.4.2-plus.3 and PokeTimerPlus 0.3.2
checked: 2026-12-23
---

In Gen 4, an egg is decided in two moments, by two separate RNGs that start from the same seed:

| Moment | What it sets | What moves it |
|---|---|---|
| **Held**: the Day-Care Man gets an egg | **Shiny**, nature, gender, ability | The **Coin Flip** app: 1 advance per flip. Each egg made: 1 |
| **Pickup**: you take the egg | The **IVs** | Chatot, people walking around |

The coin does both jobs here: its heads and tails tell you which seed you hit, and each flip brings you one advance closer
to the shiny.

In HeartGold or SoulSilver? It's easier there: [shiny eggs in HGSS](/pokeguideplus/hgss/shiny-egg-breeding/).

## 1. Find a seed {#target}

**Gen 4 → Eggs**, **Searcher** tab, with your profile.

1. *Held Advances* **10** and **30**: the flips you'll do in all. *Pickup Advances* 0 and 0. *Delay* 600 to 1200.
2. **Settings:** the *Egg Specie* and the *Compatibility* the Day-Care Man gave. Tick *Masuda* if your parents come from
   games in different languages: about five times more shinies.
3. **Filters:** *Shiny* Star/Square, and a nature, gender or ability if you like. Leave the IVs open.
4. **Search** and pick a result. Note its **Held advance**. Right-click → **Generate times for seed**, pick a date and
   time, then in **Calibration** set *Delay* 20 and **Generate**: the seeds around yours, with their coin flips.

## 2. Save with no egg waiting {#prepare}

Leave both parents at Solaceon's Day Care, without an Everstone, and **save before the man has an egg**. An egg he
already holds is already decided: refuse it or take it, and save after that.

## 3. Hit the seed and flip {#held}

1. PokeTimerPlus: **DS**, RNG **DPPt Static**, *Target delay* and *Target second* from Seed to Time. The attempt is the
   one of the [static guide](/pokeguideplus/dppt/static/#seed).
2. After loading, **don't walk**. Open Coin Flip and compare about ten flips with your seed's (**Search Flips** finds which
   one you hit). Wrong seed: *Delay hit*, **Update**, reset.
3. Right seed: go on until you've flipped **as many times as the Held advance**, counting the flips of the check. For Held
   advance 17: 17 flips in all.
4. Now walk or cycle until the Day-Care Man has an egg. If it takes a while, that's fine: a check that makes no egg
   costs nothing.
5. **Save in front of him**, take the egg and hatch it.

Shiny? If the IVs don't matter to you, you're done.

**Large Held advances:** the Pokétch's friendship app moves this RNG by 12 each time you open it or double-tap a Pokémon.
In the **Generator** tab, right-click a row → **Calculate Poketch** gives the taps and flips. The coin is enough below 30.

## 4. Choosing the IVs {#pickup}

Reset to the save in front of the man: the egg stays shiny, and you can hit another seed for its IVs.

1. Eggs **Searcher**: *Held Advances* 0 and 0 with **no** Shiny or nature filter, *Pickup Advances* 5 to 30, your IVs in
   the filters. In **Settings**, both parents' exact IVs (*Parent A* is the one you left first).
2. Hit that seed, open the menu at once (it stops people from walking) and check it with the coin: here the flips cost
   nothing.
3. Play Chatot's cries until you've heard the pitch of the advance just **before** your target, as in the
   [static guide](/pokeguideplus/dppt/static/#advance), then close the menu and take the egg at once.
4. Hatch it and work out its IVs with the [IV Calculator](/pokeguideplus/iv-calculator/). Off by one or two? Change the
   number of cries by as much.

People walk around in Solaceon Town, so expect several tries. In these games an egg can also inherit the same stat
twice, so it sometimes takes fewer than three IVs from its parents; HP and Defense are the least likely. PokeFinderPlus
counts that in.

## When it goes wrong {#problems}

- **Not shiny on the right seed:** recount the flips, check's included. An app opened by mistake (friendship) also moves
  this RNG.
- **He had an egg as soon as you loaded:** the save was made too late. Take the egg and save again.
- **You always land one delay off:** see the [static guide](/pokeguideplus/dppt/static/#check).
