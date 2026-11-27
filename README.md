# The World in One Day — Thursday 26 November 2026

[![make.fun](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/rank.svg?repo=akbare12/news-26-b100-numbers)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/reward.svg?repo=akbare12/news-26-b100-numbers)](https://make.fun/bounty/news-image-20261126)

One image that sums up the world's news of **Thursday 26 November 2026** — 50 stories across 12 regions, in a new layout (V96): masthead + DATE CHECK, the ALSO column first, three stacked hero bands beside a 2×5 card grid, a world-map strip, a timeline strip, and a sources footer.

## Layout (V96)

Masthead + DATE CHECK · ALSO (3 columns) first · 3 hero bands stacked on the left, 2×5 card grid on the right · full-width world-map strip · timeline strip · sources footer.

## The three heroes

1. **Macy's 100th Thanksgiving Parade postponed** — the centenary parade, due Thu 26 Nov, moves to Sat 28 Nov, 08:30 ET, as a huge East Coast storm brings 60 mph gusts. First weather delay ever.
2. **IRGC claims 2 tankers hit by mines** — two tankers claimed exploded north of Khasab, Oman, one a supertanker carrying 2 million barrels. UKMTO confirms a blast 50 nm west of Dubai.
3. **Trump tariffs: markets rebound** — European and Asian markets rebound after the US tariff salvo on 14 partners (China 20% at the top) is judged milder than feared.

Every hero carries a **WHY IT MATTERS** line, and every story on the page carries a literal tag: **[C] confirmed · [R] reported · [CL] claim**.

## The 10 cards

Gaza (Hamas education chief killed) · Kyiv (mall hit, 7 wounded) · Bogor (mine flood, 13 dead, 13 missing) · Netanyahu (judge urges bribery charge dropped) · North Korea (Kim tours nuclear plant) · SpaceX (FCC clears 1m orbital data satellites) · UK migration (77,000, lowest since 1997) · Russia (record post-Soviet military budget) · Bangkok oil depot blast (7 hurt) · Germany (2 suspects held over synagogue plot).

## ALSO — 37 more stories

Eisenkot's coalition deal, Merz's Russia warning, UK drone alert, Norse Atlantic halting flights, Poundland in administration, Malaysia suing Google, Kenya's Ebola-facility ruling, Belarus–Zelensky, Kushner calling Putin a "grandmaster of politics", Estonia closing its border, Copernicus above 2°C, Nvidia halting AI-server shipments, record US Bitcoin funds, the 18% Indonesia tariff, Hernandez de Cos at the ECB, Musk's SpaceX-share plan, gold, Nvidia's fall, S&P futures, OPEC+, and more. Items from 25 Nov are marked **[CL] 25 Nov** explicitly.

## DATE CHECK

Two lines name the big stories deliberately left out because they are **not** 26 Nov: COP31 failed 22 Nov · Shenzhou-24 launched 25 Nov · Cairo tanker blast, 31 killed, 25 Nov · Cartagena hostages freed 25 Nov · Australia–Solomon pact 25 Nov · UK energy +26% 25 Nov · Huawei verdict 24 Nov.

## How it is built

- `gen.py` renders `entry.png` (1024×1024, Pillow, build time only) with layout asserts: 50 stories, 12 regions, map dots ≥18 px with labels ≥9 px away and never touching, art inside its own box, ALSO at 10 px.
- `main.py` is standard library only (`os` + `shutil`) — it copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`. No network, no Pillow at run time.
- Verified with a stdlib-only venv simulation: fresh venv without Pillow, different working directory, empty output dir, read-only repo copy — `main.py` exits 0 and the output hash matches `entry.png`.

Sources: Reuters · AP · BBC · CNN · NPR · UKMTO · ONS · KCNA.
