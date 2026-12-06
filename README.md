# The World in One Day — Saturday, 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Biose-dot/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Biose-dot/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A newspaper front page that sums up the world's news of Saturday, 5 December 2026 in a single 1024x1024 image. The masthead and date are unmissable, the lead story is the US F-16 that went down near the Strait of Hormuz, and 32 more stories are grouped by region below it.

## How it is made

`generate.py` draws the whole page with PIL (no network, no clock, no randomness — every run produces byte-identical output), and `main.ts` copies the resulting `entry.png` to the output directory.

```sh
python3 generate.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`main.ts` is a Node 22 program using only the standard library. It also prints a warning on stderr if the picture is past the gate limits (1 MiB, 1024x1024).

## Stories covered

Lead story: US F-16 fighter jet goes down near the Strait of Hormuz; the pilot is rescued by a US drone boat and is in good shape, President Trump confirmed. The cause of the crash has not been confirmed.

Middle East:

- Iran-linked Handala hackers stole US jail inmate data and sent bomb threats to US prisons
- Israeli forces killed six armed suspects near a security zone in southern Syria
- Taybeh village lit its Christmas tree days after settlers set fire to a church
- Qatar emir and Trump discussed maritime security and Gaza
- Heavy rains flooded displacement camps in Gaza

Americas:

- Ex-Trump adviser John Bolton sentenced to 6 months in prison for mishandling classified information
- Trump picks UN Ambassador Mike Waltz as next White House press secretary
- Leaflets dropped over Cuba in a reported US operation
- Man shot by an ICE officer in Texas, now in hospital
- Judge struck down a Trump policy on detaining lawful refugees
- Storm floods Southern California; emergency declared in Los Angeles and Ventura counties
- Democrats won 260 House seats, their most since 1990

Europe:

- US envoys head to Moscow and Dublin after Abu Dhabi Ukraine talks ended with no breakthrough
- Russian strike on a Kyiv shopping mall killed 4 and injured 7 or more
- Germany summoned the Russian ambassador after a drone attack damaged its embassy in Kyiv
- Explosion at the Russian nuclear weapons research centre in Sarov killed 5 employees

Asia-Pacific:

- Papua unrest death toll rises to 62 after the independence anniversary
- Fire in a Chinese traffic tunnel kills 26
- Militants took foreign hostages at the Barrick Reko Diq copper-gold mine in Pakistan
- Hong Kong jury convicted three men of murdering influencer Abby Choi
- India central bank raised its key rate 50 basis points to 6%

Tech & Markets:

- US payrolls fell 6,000 in November, against a forecast rise of 90,000
- Nasdaq fell 2.37% and the S&P 500 fell 1.47%
- Nvidia fell 7.8%, delayed its quarterly 10-Q and disclosed material weaknesses
- Bitcoin broke below $50,000 for the first time since August 2024
- TSMC pledged another $100B of US investment; Trump says the US leads the AI race with China
- King Charles III and tech leaders unveiled principles on AI risks

World:

- UN appealed for $2.8B in aid for the Horn of Africa as hunger and famine risk grow
- WMO warned a powerful El Nino could continue into 2027
- Putin to skip the Trump-hosted G20 summit in Florida; Lavrov to lead the delegation
- 23 African migrants died after their boat sank off Tunisia
- Ex-president Rodrigo Duterte gave testimony at the ICC

Sources: Reuters, AP, Al Jazeera, BBC — reported 5 December 2026.
