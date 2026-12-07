---
description: Ruby and Sapphire RNG manipulation on retail - why a dry internal battery gives a fixed seed (5A0), and the order to follow the Ruby and Sapphire guides in.
checked: 2026-12-06
---

## Dry battery, fixed seed {#battery}

Ruby and Sapphire seed their RNG from the cartridge's internal clock. When the clock's battery is dry, the game says
so on start-up ("The internal battery has run dry…") and the RNG starts from the same seed every time: **5A0**
(hexadecimal). Every guide here assumes that: one timing from a reset, like [Emerald](/pokeguideplus/emerald/introduction/).

Most original cartridges' batteries are dry by now. If yours still works, the clock moves the seed every minute and
these guides don't apply as written. A dry battery only costs you the clock-based events (berries growing, tides).

## Why start here {#why}

Ruby and Sapphire are the only Gen 3 games where you can **choose your Trainer ID and Secret ID** with a single timed
press, which makes a shiny-only playthrough possible from the first Pokémon.

## The order {#order}

1. [Trainer ID and starter](/pokeguideplus/rs/tid-starter/): IDs that make your chosen advance shiny, then a shiny
   starter on it.
2. [Static encounters](/pokeguideplus/rs/static/) and [wild encounters](/pokeguideplus/rs/wild/).
3. [Roaming Latios and Latias](/pokeguideplus/rs/roamers/), [Rock Smash](/pokeguideplus/rs/rock-smash/) and the
   [Safari Zone](/pokeguideplus/rs/safari-zone/).

New to RNG? Read [Getting started](/pokeguideplus/getting-started/) and
[Timers and calibration](/pokeguideplus/timers-and-calibration/) first.
