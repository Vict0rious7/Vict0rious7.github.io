---
description: "Find the Secret ID and TSV of a new Omega Ruby or Alpha Sapphire game: launch a few new games, note when and which Trainer ID, and PokeFinderPlus works out the rest."
status: retail-author
facts:
  You need: Omega Ruby or Alpha Sapphire on a 3DS or 2DS, a computer next to it, PokeFinderPlus
  Time: About 4 new games of a few minutes each, then seconds
toc: true
written_for: PokeFinderPlus 4.4.2-plus.3 (Gen 6 → IDs, OR/AS tab)
checked: 2026-12-10
---

Your [TSV](/pokeguideplus/glossary/#tsv) is what every shiny you RNG must match, and it comes from your
[Secret ID](/pokeguideplus/glossary/#tid-sid), which the game never shows. In Omega Ruby and Alpha Sapphire you can
work it out on a new game, with no Pokémon to catch.

With no save on the cartridge, the RNG that draws your ID starts from a fixed number plus the moment you launch the
game, in milliseconds. So:

1. You launch a few new games and note **when** you launched each one and **which TID** it gave. PokeFinderPlus finds
   the fixed number, your **base seed**.
2. For the game you keep, its launch time and TID give its **SID and TSV**.

The TID itself is whatever you get: choosing it needs a launch on the exact millisecond. This guide finds your SID and
TSV, which is what shiny RNG needs.

!!! warning "A new game deletes your save"
    This guide starts from an empty save, and the method only works while there's none. Move anything you want to keep
    to Pokémon Bank first, and don't save until the last step.

!!! note "Credits"
    Method: BZL's 6genTidSearch, used with his permission
    ([his OR/AS guide](https://blog.bzl-web.com/entry/2020/08/24/225424), in Japanese).

## 1. Delete your save {#save}

On the title screen, hold **Up + B + X** and confirm. Then close the game (**HOME** → **Close**).

## 2. Launch new games {#launches}

1. Open **PokeFinderPlus** → **Gen 6** → **IDs**, tab **OR/AS**.
2. In the HOME menu, select the game. Press **A on the console and Space on the computer together** (Space is the
   **Launch (Space)** button). The first launch counts as 0 ms; each next one is timed from it.
3. Play the intro. At the name, answer **Yes** the first time: a "No" moves the RNG and the ID with it. Your TID is on
   your trainer card as soon as the intro ends.
4. Type the TID in the **TID** column of that launch.
5. **Don't save.** HOME → **Close**, and launch again with A + Space.

Do this **4 times**. Fewer launches give many possible seeds; PokeFinderPlus asks before searching with fewer.

Pressed Space by mistake? Select the row and click **Remove**.

## 3. Find your base seed {#base-seed}

Click **Search**. Each result is a **Base Seed** that explains every launch; the **Launch** columns say how many ms
each launch was off.

- **One result:** that's it.
- **Several:** pick the one whose offsets are small, or launch once more and search again.
- **No result** ("No base seed explains these launches."): a TID was mistyped, or a launch was further off than
  **Tolerance (ms)** (500 by default, so half a second either way). Check the TIDs, or raise it to 1000.

## 4. Your SID and TSV {#sid-tsv}

Keep the **last** game you launched: it's still running.

Click the base seed. The **SID Finder** is filled from your last launch (**Launch Time (ms)** and **TID Obtained**)
and finds its ID at once:

| Column | What it means |
|---|---|
| Seed | The seed your launch used |
| Off (ms) | How far your launch was from where PokeFinderPlus expected it |
| TID, SID, TSV, TRV | Your IDs. **TSV** is the one shiny RNG asks for (TRV plays no part in shininess) |

If you answered "No" at the name in that game, type how many times in **Name "No" Count** and click **Find** again.

One row: that's your SID and TSV. Save the game, and put your TID and SID in a Gen 6 profile in PokeFinderPlus
(**Gen 6 Tools** → **Profile Manager**).

Two rows or more (rare: the same TID twice within the tolerance): close the game without saving and launch one more
new game with A + Space. It becomes the last launch.

Prefer another TID? Close without saving and launch again: every new launch with its TID works with the same base
seed.
