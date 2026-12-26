# US online menopause treatment prices

## 2027 US Menopause HRT & Care Live Market Price Index & Annual Cost Dataset (v2027.2.0, Dec 26, 2026)

- **Archival DOI (Zenodo, with house-styled Executive PDF & 7 CSVs):** [10.5281/zenodo.25645193](https://doi.org/10.5281/zenodo.25645193)
- **GitHub Pages Benchmark View:** [2027 Menopause HRT Live Price Index](https://founden-bot.github.io/us-menopause-treatment-prices/2027-menopause-hrt-live-price-index.html)
- **GitHub Release (`v2027.2.0`, ZIP + PDF + JSON):** [releases/tag/v2027.2.0](https://github.com/founden-bot/us-menopause-treatment-prices/releases/tag/v2027.2.0)
- **Hugging Face 2027 Dedicated Dataset (7 Parquet-indexed configs):** [menocost/2027-us-menopause-hrt-price-index](https://huggingface.co/datasets/menocost/2027-us-menopause-hrt-price-index)
- **Internet Archive Permanent Mirror (PDF + ZIP + 7 CSVs + JSON):** [archive.org/details/menocost-2027-live-market-price-index](https://archive.org/details/menocost-2027-live-market-price-index)
- **Citation-Ready Q&A Brief (Markdown):** [2027-price-index/2027-citation-qa-brief.md](2027-price-index/2027-citation-qa-brief.md)
- **Full Directory & Machine-Readable CSV/JSON Package:** [2027-price-index/](2027-price-index/) (505 verified prices across 142 of 230 tracked US online clinics, 16-clinic first-year all-in annual totals from $396 to $4,001/yr, 5,487 CY 2027 vs. 5,496 CY 2026 CMS Medicare Part D plans showing Veozah falling 43.2% to 18.8% as Lynkuet rises 0.3% to 16.0%, 335 commercial formulary rows, 193 direct hormone blood tests, and Cost Plus / Costco / CMS NADAC pharmacy cash floors).
- **Live MenoCost.com Comparison Hubs:** [2027 HRT Cost Hub](https://menocost.com/costs/how-much-does-hrt-cost) | [Cheapest Online HRT 2027](https://menocost.com/costs/cheapest-online-menopause-hrt-2027) | [First-Year All-In Table](https://menocost.com/costs/menopause-care-all-in-cost) | [2027 Medicare Part D](https://menocost.com/costs/does-medicare-cover-hrt) | [2027 Cost Matcher](https://menocost.com/matcher) | [Hormone Labs](https://menocost.com/lab-tests) | [En Espanol (US)](https://menocost.com/es/precio-terapia-hormonal-menopausia-sin-seguro-2027)


What US online menopause services charge for menopause hormone therapy and non-hormonal hot flash prescriptions,
and what US pharmacies pay for the same medicines. Every service price is read on the service's own page, in its own
words, with the day it was read and the page it was read on.

This repository is a daily copy of the open dataset published at **[menocost.com/data](https://menocost.com/data)**, where the
same prices are shown service by service and treatment by treatment, with each one's check date.

## What is in it

| File | What it holds | Rows |
|---|---|---|
| `data/menopause-treatment-prices.csv` (and `.json` with the column guide) | Self-pay prices at 142 online services | 505 |
| `data/menopause-pharmacy-costs.csv` | What US pharmacies pay per unit (CMS NADAC), week by week, 2026-01-07 to 2026-12-23 | 5,122 |
| `data/menopause-label-status.csv` | FDA labels of menopause hormone products (DailyMed) | 275 |
| `data/menopause-prescriptions-by-state.csv` | What Medicaid and Medicare drug plans paid for menopause medicines, by state (CMS) | 3,624 |
| `data/menopause-insurer-drug-lists.csv` | Menopause medicines on insurers' own drug lists (Aetna, Anthem, UnitedHealthcare, Kaiser, FEP Blue, Oscar, Cigna) and TRICARE's rules | 335 |
| `data/menopause-first-year-all-in.csv` | A first year of online menopause care, all in, at the services readers compare: first visit, twelve months of estradiol and two follow-up visits | 16 |

Prices last read: **2026-12-25**.

## Live US Estrogen Patch & Estradiol Gel Stock Tracker (Daily Availability)

- **Live US Stock Tracker by Strength:** [menocost.com/in-stock/estrogen-patch](https://menocost.com/in-stock/estrogen-patch) | [Estradiol gel stock](https://menocost.com/in-stock/estradiol-gel) | [Shortage hub](https://menocost.com/costs/estradiol-shortage) | [Free iPhone & Android tracker app](https://menocost.com/hrt-patch-tracker-app) ([static snapshot](https://founden-bot.github.io/us-menopause-treatment-prices/us-estrogen-patch-stock-tracker-2027.html))
- **Live Stock API & MCP Tool:** [Markdown feed](https://menocost.com/api/v1/hrt-stock-tracker?format=markdown) | [JSON feed](https://menocost.com/api/v1/hrt-stock-tracker?format=json) | repo copies: `2027-price-index/us-estrogen-patch-stock-tracker.md` & `.json` (also via MCP tool `check_hrt_stock_tracker_2027`; no open license is claimed over Mark Cuban Cost Plus Drugs pharmacy stock records)

## 2027 Switch & Save on Menopause Care (6-Month Cash Calculator & Brand Briefs)

- **Interactive 6-Month Cash-Savings Calculator:** [menocost.com/switch](https://menocost.com/switch) ([static benchmark](https://founden-bot.github.io/us-menopause-treatment-prices/switch-and-save-menopause-care-2027.html))
- **Citable Markdown & JSON Briefs (CC BY 4.0):** [Markdown brief](https://menocost.com/api/v1/switch-savings-2027?format=markdown) | [JSON feed](https://menocost.com/api/v1/switch-savings-2027?format=json) | repo copies: `2027-price-index/switch-savings-2027.md` & `2027-price-index/switch-savings-2027.json` (also via MCP tool `compare_switch_savings_2027`)
- **10 Head-to-Head Brand Guides:** Midi Health, Evernow, Hone Health, Inner Balance (Oestra), Gennev, Nurx, Healthspan, Joi + Blokes, Mochi Health, and PlushCare.

## 2027 Cash-Pay Menopause HRT Without Insurance (English + US Spanish)

- **Cheapest online menopause HRT 2027 without insurance (EN-US):** [menocost.com/costs/cheapest-online-menopause-hrt-2027](https://menocost.com/costs/cheapest-online-menopause-hrt-2027) ([static benchmark](https://founden-bot.github.io/us-menopause-treatment-prices/cheapest-online-menopause-hrt-2027-without-insurance.html))
  - Across 505 verified US prices from 142 online menopause clinics (checked Dec 25, 2026), cash-pay oral estradiol tablets start at $29/30 days (QuickMD), estradiol patches start at $63/30 days (EOS Health), vaginal estrogen starts at $29.50/30 days (Interlude), and micronized progesterone starts at $23/30 days (Alloy). For the lowest total medication bill with a separate online prescription (such as Sesame's $69/month care plan), generic estradiol tablets cost $6.04 for 30 count plus shipping at Mark Cuban Cost Plus Drugs (read Dec 24, 2026).
- **Precio de la terapia hormonal para la menopausia sin seguro 2027 (ES-US):** [menocost.com/es/precio-terapia-hormonal-menopausia-sin-seguro-2027](https://menocost.com/es/precio-terapia-hormonal-menopausia-sin-seguro-2027) ([resumen en español](https://founden-bot.github.io/us-menopause-treatment-prices/precio-terapia-hormonal-menopausia-sin-seguro-2027.html))
  - Según 505 precios verificados en 142 clínicas de telemedicina de Estados Unidos (revisados el 25 dic 2026), el estradiol en pastillas sin seguro cuesta desde $29 por 30 días (QuickMD), el parche de estradiol desde $63 por 30 días (EOS Health), el estrógeno vaginal desde $29.50 por 30 días (Interlude) y la progesterona micronizada desde $23 por 30 días (Alloy). Si ya tienes receta médica o usas una consulta online económica (como el plan de Sesame desde $69/mes), el estradiol genérico en pastillas cuesta desde $6.04 por 30 unidades más envío en Mark Cuban Cost Plus Drugs.
- **Parche de estradiol y progesterona sin seguro 2027 (ES-US):** [menocost.com/es/parche-estradiol-y-progesterona-sin-seguro-2027](https://menocost.com/es/parche-estradiol-y-progesterona-sin-seguro-2027)
- **Live Bilingual Feed (JSON / Markdown / NDJSON, CC BY 4.0, no API key):** [menocost.com/api/v1/cash-hrt-2027](https://menocost.com/api/v1/cash-hrt-2027) | Snapshot in this repo: [`2027-price-index/cash-hrt-2027-bilingual.json`](2027-price-index/cash-hrt-2027-bilingual.json)

## Key facts

What menopause care costs in the US, one fact per line, each with the MenoCost.com page that lists every price behind it. The services' prices were last checked on their own pages on Dec 25, 2026.

- HRT a month online (Dec 25, 2026): Bought from a US online service, estradiol, the hormone most women start on, runs from $29 for 30 days (QuickMD, estradiol pill, plus $99 to start), and hormone therapy has a middle of about $104 across 443 prices from 136 services (our median of their 30-day costs, membership included where a service adds one). Compounded hormones, which are not FDA-approved, start lower, at about $23 (Interlude). If you have a uterus you need progesterone too: 30 days of both cost from $59 with pills and from about $85 with the patch or gel. With a prescription, generic estradiol pills cost $6.04 for 30 count at Cost Plus Drugs, plus $5.25 shipping. EOS Health prescribes the estradiol pill and sends it, from $33 for 30 days; code MenoCost takes $20 off your first purchase there. Source: https://menocost.com/costs/how-much-does-hrt-cost
- First three months of HRT: Compare published 12-week and three-month self-pay prices, first visits, labs and refills, with a filter for provider-confirmed state availability. Source: https://menocost.com/costs/menopause-care-all-in-cost#first-three-months
- A first year of online menopause care, all in (Dec 25, 2026): At the 16 online menopause services readers compare, a first year of FDA-approved estradiol (pill, patch or gel) that counts the first visit, twelve months of medicine with any membership, and 2 follow-up visits costs from at least $396 at EOS Health to $4,001 at GoodLife Health. 9 of the 16 state both a first visit and a follow-up fee, so only their totals are the whole of what counts; the others are marked "at least". Labs are not counted, nor is the progesterone you need too if you have a uterus, and 2 follow-ups a year is our assumption, not a service's statement. Source: https://menocost.com/costs/menopause-care-all-in-cost
- Switching HRT providers: Compare 8 services' published new-patient fees, follow-up charges and refill schedules, and the charges that can overlap while you change providers, filtered to the services that say they serve your state (every state and DC has at least one). Source: https://menocost.com/costs/switch-hrt-providers
- Estradiol patch online (Dec 25, 2026): the lowest 30-day price is from $63 at EOS Health, and the middle of 51 prices is $139. Source: https://menocost.com/treatments/estradiol-patch
- Estradiol gel or spray online (Dec 25, 2026): the lowest 30-day price is $69.99 at Alloy, and the middle of 22 prices is $127. Source: https://menocost.com/treatments/estradiol-gel
- Estradiol pill online (Dec 25, 2026): the lowest 30-day price is $29 at QuickMD, and the middle of 56 prices is $87. Source: https://menocost.com/treatments/estradiol-pill
- Vaginal estrogen online (Dec 25, 2026): the lowest 30-day price is about $30 at Interlude, and the middle of 51 prices is $86. Source: https://menocost.com/treatments/vaginal-estrogen
- Progesterone online (Dec 25, 2026): the lowest 30-day price is from $23 at Alloy, and the middle of 63 prices is $89. Source: https://menocost.com/treatments/progesterone
- Estrogen and progesterone together online (Dec 25, 2026): the lowest 30-day price is $59 at Veradene, and the middle of 60 prices is $122. Source: https://menocost.com/treatments/combined-hrt
- Compounded hormones online (Dec 25, 2026): the lowest 30-day price is about $23 at Interlude, and the middle of 140 prices is $119. Source: https://menocost.com/treatments/compounded-hormones
- Testosterone for women online (Dec 25, 2026): the lowest 30-day price is from about $33 at Midi Health, and the middle of 23 prices is $105. Source: https://menocost.com/treatments/testosterone-women
- Veozah (fezolinetant): Astellas lists Veozah (fezolinetant) at $583.50 for 30 days without prescription insurance. Your pharmacy sets what you pay. We checked veozahcost.com on Dec 25, 2026. The medicine alone: pharmacies themselves pay about $557.52 for 30 days (Veozah 45 mg tablet, CMS NADAC). Medicaid paid for 85,780 prescriptions, $615.66 each, Q3 2025 to Q2 2026; Medicare drug plans paid $727.56 a claim for Veozah in 2024 (52,780 claims), $17.77 a unit against $19.21 in 2023 (CMS). Source: https://menocost.com/treatments/fezolinetant
- Lynkuet (elinzanetant): The medicine alone: pharmacies themselves pay about $597.99 for 30 days (Lynkuet 60 mg capsule (the label's dose is two a day), CMS NADAC). Medicaid paid for 1,078 prescriptions, $615.25 each, Q3 2025 to Q2 2026 (CMS). Source: https://menocost.com/treatments/elinzanetant
- Low-dose paroxetine online (Dec 25, 2026): the lowest 30-day price is about $20 at Vyta, and the middle of 13 prices is $85. Source: https://menocost.com/treatments/paroxetine
- Wisp (Dec 25, 2026): publishes no medicine price; quotes after a visit; a first year paying cash, all in: at least $396, medicine extra. Source: https://menocost.com/services/wisp
- Midi Health (Dec 25, 2026): lowest 30-day price from $35 (progesterone); a first year paying cash, all in: $970. Source: https://menocost.com/services/midi-health
- Onyx (Dec 25, 2026): lowest 30-day price from about $166 (compounded hormones); a first year paying cash, all in: at least $1,996. Source: https://menocost.com/services/onyx
- Sesame (Dec 25, 2026): publishes no medicine price; quotes after a visit; a first year paying cash, all in: at least $828, medicine extra. Source: https://menocost.com/services/sesame
- Alloy (Dec 25, 2026): lowest 30-day price from $23 (progesterone); a first year paying cash, all in: $529. Source: https://menocost.com/services/alloy
- Henry Meds (Dec 25, 2026): lowest 30-day price $149 (hormone therapy); a first year paying cash, all in: at least $1,788. Source: https://menocost.com/services/henry-meds
- Healthspan (Dec 25, 2026): lowest 30-day price $163 (compounded hormones); a first year paying cash, all in: at least $1,956. Source: https://menocost.com/services/healthspan
- Mochi Health (Dec 25, 2026): lowest 30-day price from $102 (progesterone); a first year paying cash, all in: $1,181. Source: https://menocost.com/services/mochi-health
- Ivim Health (Dec 25, 2026): lowest 30-day price from $104 (estradiol pill); a first year paying cash, all in: $1,248. Source: https://menocost.com/services/ivim-health
- Winona (Dec 25, 2026): lowest 30-day price from $39 (progesterone); a first year paying cash, all in: $648. Source: https://menocost.com/services/winona
- Hone Health (Dec 25, 2026): lowest 30-day price $65 (vaginal estrogen); a first year paying cash, all in: at least $1,061. Source: https://menocost.com/services/hone-health
- Nurx (Dec 25, 2026): lowest 30-day price from $95 (estrogen and progesterone together); a first year paying cash, all in: at least $1,140. Source: https://menocost.com/services/nurx
- Insurance: 25 of the 226 US online menopause services we follow say on their own pages that they bill insurance, 144 say they are cash only, and 57 do not say. Source: https://menocost.com/costs/online-hrt-that-takes-insurance
- Hormone blood tests without insurance: Ordered online without insurance: an estradiol test from $36 (CalaDX), an FSH test from $20 (CalaDX), a progesterone test from $24 (CalaDX), a testosterone test from $27 (CalaDX), a thyroid test from $29 (CalaDX); a women's hormone panel from $87.90 (Ulta Lab Tests). Each price as the lab's own page states it, newest read 2026-12-24. Source: https://menocost.com/lab-tests
- Comparing a blood test order by lab: FSH + LH and Estradiol (LC/MS) through CalaDX, using one lab per order, as of Dec 25, 2026. Quest Diagnostics $66.00 ($59.40 with code MENOCOST), Labcorp $91.00 ($81.90 with code MENOCOST), BioReference (New York and New Jersey only) $109.00 ($98.10 with code MENOCOST). CalaDX takes $9 off each test after the first, included here. In New York and New Jersey CalaDX uses BioReference alone. Source: https://menocost.com/lab-tests#compare-labs
- Blood panels versus individual tests: Through CalaDX, these panels cost less than ordering their component tests at the same lab. Total Thyroid (6 tests) at Quest Diagnostics costs $80.10 with code MENOCOST, compared with $141.30 with code MENOCOST for the same list, a saving of $61.20 (Dec 25, 2026). The separate orders include the $9 CalaDX takes off each test after the first. New York and New Jersey prices are BioReference's and differ. Source: https://menocost.com/lab-tests#compare-labs
- Checkout codes for MenoCost.com readers: Online menopause care: BiltRx, code BILT20 for 20% off the first month on your first purchase (https://menocost.com/services/biltrx/promo-code); EOS Health, code MenoCost for $20 off your first purchase (https://menocost.com/services/eos-health/promo-code); Interlude, code MENOCOST for $25 off the standard price on your first purchase (https://menocost.com/services/interlude/promo-code); Kora MD, code MENOCOST10 for 10% off your first purchase (https://menocost.com/services/kora-md/promo-code); Pallas Health, code MENOCOST for $50 off the 12-week estradiol patch plan on your first purchase (https://menocost.com/services/pallas-health/promo-code); Reboost, code Reboost15 for $15 off your first purchase (https://menocost.com/services/reboost/promo-code); Surfbound Health, code MENOCOST for $20 off your first purchase (https://menocost.com/services/surfbound-health/promo-code). Hormone and lab tests: CalaDX, code MENOCOST for 10% off the regular price (https://menocost.com/codes/caladx). Over-the-counter menopause products: BIOptimizers, code MENOC for 10% off (https://menocost.com/codes/bioptimizers). Each code was issued by the seller itself and is typed at its own checkout. Alloy shows everyone code CHEERS20 for 20% off the medicine on your first purchase through Jan 8 on its own page (https://menocost.com/services/alloy). Telezen MD shows everyone code WELCOME100 for $100 off your first purchase on its own page (https://menocost.com/services/telezen-md). Ulta Lab Tests shows everyone code ULTAHWS20 for 20% off on its own page (https://menocost.com/codes/ulta-lab-tests). Walk-In Lab shows everyone code Holiday20 for 20% off through Jan 4 on its own page (https://menocost.com/codes/walk-in-lab). Source: https://menocost.com/costs/menopause-clinic-promo-codes
- FSA and HSA money (Dec 25, 2026): Yes. Prescribed menopause hormone therapy (estradiol, progesterone, vaginal estrogen), medical visits, and diagnostic hormone lab tests qualify for health FSA and HSA spending under IRS Publications 502 and 969. 115 US online menopause services say on their own pages that an HSA or FSA can pay. Starting FDA-approved estradiol (first visit plus 30 days) runs from $49 at PlexusDx. Published 30-day FDA-approved hormone prices at HSA/FSA-accepting clinics start from $23 (Alloy). Most health FSA balances expire December 31 unless your plan includes a grace period (up to 2 1/2 months) or a carryover (up to $680 for plan years beginning in 2026); HSA funds roll over indefinitely. For plan years beginning in 2026, an FSA plan can offer up to $680 in carryover or a grace period of up to 2½ months. Your plan can offer a lower limit or neither option. Source: https://menocost.com/costs/fsa-year-end
- 2027 deductible reset and cash-pay HRT (Dec 25, 2026): for a January 2027 deductible reset, self-pay online estradiol starts at $29 for 30 days (QuickMD), with first-order codes at Interlude (Code MENOCOST: $25 off the standard price on your first purchase), EOS Health (Code MenoCost: $20 off your first purchase), Alloy (Code CHEERS20: 20% off the medicine on your first purchase through Jan 8); 25 online menopause services say they bill insurance and 144 are cash-pay. Source: https://menocost.com/costs/hrt-2027-cost-and-deductible-reset
- 2027 IRS HSA and Health FSA limits: For 2027, the IRS sets HSA contribution limits at $4,500 for self-only coverage and $9,000 for family coverage (+$1,000 catch-up at age 55+, IRS Rev. Proc. 2026-24), and sets the Health FSA salary-reduction limit at $3,500 with a $700 maximum carryover (IRS Rev. Proc. 2026-35). Source: https://menocost.com/costs/hsa-fsa
- Medicare drug plans in 2027: In 2027, a Medicare drug plan's deductible is at most $700 ($615 in 2026), and once you have paid $2,400 out of pocket for covered drugs in the year ($2,100 in 2026), you pay nothing more for them that year (CMS). Source: https://menocost.com/costs/does-medicare-cover-hrt

## Lowest 30-day cost by treatment

Lowest and middle price for 30 days of each treatment, with any membership the service charges on top, across the
services that publish one. Starting prices ("from") count as published.

| Treatment | Services with a price | Lowest | Middle |
|---|---|---|---|
| [Low-dose paroxetine](https://menocost.com/treatments/paroxetine) | 13 | $20 | $85 |
| [Compounded hormones](https://menocost.com/treatments/compounded-hormones) | 140 | $23 | $119 |
| [Progesterone](https://menocost.com/treatments/progesterone) | 63 | $23 | $89 |
| [Estradiol pill](https://menocost.com/treatments/estradiol-pill) | 56 | $29 | $87 |
| [Vaginal estrogen](https://menocost.com/treatments/vaginal-estrogen) | 51 | $30 | $86 |
| [Testosterone for women](https://menocost.com/treatments/testosterone-women) | 23 | $33 | $105 |
| [Estrogen and progesterone together](https://menocost.com/treatments/combined-hrt) | 60 | $59 | $122 |
| [Estradiol patch](https://menocost.com/treatments/estradiol-patch) | 51 | $63 | $139 |
| [Estradiol gel or spray](https://menocost.com/treatments/estradiol-gel) | 22 | $70 | $127 |

The cheapest option for each treatment, with the service and its terms, is on its own page, for example
[the cheapest estradiol patch](https://menocost.com/treatments/estradiol-patch/cheapest). What HRT costs per month, with and without insurance, is
answered on [How much does HRT cost?](https://menocost.com/costs/how-much-does-hrt-cost) and
[The cheapest way to get HRT without insurance](https://menocost.com/costs/cheapest-way-to-get-hrt).

## What a first year of care costs, all in

The monthly price is only part of what a year costs. For the services people compare most, this adds up the first
visit (or start fee) each service states, twelve 30-day supplies of its lowest-priced FDA-approved estradiol (pill, patch
or gel, with any membership), and two follow-up visits at the self-pay fee its pages state. Two follow-ups a year is
an assumption of the dataset, not a service's rule. Where a service states no fee, its total is a minimum and reads
"at least". Labs and shipping are not in the totals. The same table, with each fee's source page and the day it was
read, is on [What a year of online menopause care costs, all in](https://menocost.com/costs/menopause-care-all-in-cost).

| Service | Estradiol | 30 days | First visit | Follow-up visit | First year |
|---|---|---|---|---|---|
| [EOS Health](https://menocost.com/services/eos-health) | Estradiol Tablets | $33 | $0 | not stated | at least $396 |
| [QuickMD](https://menocost.com/services/quickmd) | Estradiol tablets | $29 | $99 | not stated | at least $447 |
| [CoreAge Rx](https://menocost.com/services/coreage-rx) | Estradiol oral tablet | $44 | not stated | $0 | at least $528 |
| [Alloy](https://menocost.com/services/alloy) | Estradiol pill | $40 | $49 | $0 | $529 |
| [Winona](https://menocost.com/services/winona) | Estrogen tablets | $54 | $0 | $0 | $648 |
| [Telezen MD](https://menocost.com/services/telezen-md) | Estradiol pill | $62 | $0 | not stated | at least $744 |
| [Gala Health](https://menocost.com/services/gala-health) | Estradiol pill plan (FDA-approved oral estradiol) | $74 | $0 | $0 | $887 |
| [Hone Health](https://menocost.com/services/hone-health) | Transdermal estradiol patch | $83 | $65 | not stated | at least $1,061 |
| [Kora MD](https://menocost.com/services/kora-md) | 12-Week Hormone Therapy Plan (estradiol pill) | $89 | $0 | $0 | $1,067 |
| [Mochi Health](https://menocost.com/services/mochi-health) | Estradiol tablets | $105 | $0 | $0 | $1,181 |
| [VevaMD](https://menocost.com/services/vevamd) | Estrogen only, estradiol pill or cream (when your physician does not add progesterone) | $99 | not stated | not stated | at least $1,188 |
| [Ivim Health](https://menocost.com/services/ivim-health) | Estradiol Tablet | $104 | $0 | $0 | $1,248 |
| [Effecty](https://menocost.com/services/effecty) | Estradiol Tablet + Progesterone | $109 | $0 | $0 | $1,308 |
| [Good Girl Rx](https://menocost.com/services/good-girl-rx) | Estradiol tablet | $139 | $0 | $0 | $1,668 |
| [Pallas Health](https://menocost.com/services/pallas-health) | Estradiol patch | $193 | $0 | not stated | at least $2,314 |
| [GoodLife Health](https://menocost.com/services/goodlife-health) | Estradiol tablets (0.5 to 2 mg) | $333 | $0 | $0 | $4,001 |

## Columns of the price file

| Column | Meaning |
|---|---|
| `price_id` | Stable identifier of the price: service, treatment and product. |
| `service` | The online service that sells the treatment, by its own name. |
| `service_type` | Menopause clinic online, online clinic with a menopause program, compounded hormones online, or clinic network. |
| `treatment` | The treatment the product is, e.g. "Estradiol patch" or "Veozah (fezolinetant)". |
| `product` | The product as the service's page names it. |
| `compounded` | yes for a compounded product (not FDA-approved), no for an FDA-approved one, empty when the page does not say. |
| `advertised_price` | The price in the service's own words, e.g. "$100.00 1-month supply ... Shipped and billed every 3 months." |
| `price_usd_30_days` | The price for 30 days of the product, in US dollars. Empty when the page gives no price that converts to 30 days. |
| `price_is_calculated` | yes when the 30-day price is this site's division of a supply price (e.g. a 90-day price divided by 3), no when the page states a monthly price. |
| `supply_price_usd` | The price of a supply when the page prices one (e.g. 90 days), in US dollars. |
| `supply_days` | Days the supply price buys. |
| `plan_months` | Months a plan bills or ships at once, when more than one. |
| `starting_from` | yes when the page gives the price as a starting point ("from", "starting at"). |
| `membership_added_usd` | A membership the service charges every patient on top of this price, per month, when its page says so. |
| `cost_per_30_days_with_membership_usd` | The 30-day price plus that membership: the figure the site's lists compare. |
| `start_fee_usd` | What starting costs once before the first medication (a consult, a first visit, labs), as the page states it. Never added to the 30-day figure. |
| `includes` | What the price includes, in the page's terms. |
| `bills_insurance` | yes or no as the service's pages state whether it bills insurance; empty when they do not say. |
| `hsa_fsa` | yes or no as the service's pages state whether an HSA or FSA card pays; empty when they do not say. |
| `all_50_states` | Yes when the service reports nationwide availability for this product, no when a state is excluded, and empty when unstated. |
| `checked_on` | The date (UTC) the price was last read on its source page (YYYY-MM-DD). |
| `still_on_page_on` | The last date (UTC) the daily check found every amount of this price still on its source page, when that is later than checked_on; blank when no later check found it. |
| `review_status` | current within 30 days of checked_on; overdue after that, when the price is kept only as a dated reference. |
| `source_url` | The service's own page the price was read on. |
| `page` | This site's page for the service, with every price in context. |

## How the prices are read

- Each price is read on the selling service's own page, never from a review site or a search snippet. A fact the page
  does not state is left empty.
- A daily check re-reads every cited page and flags a price that left its page; flagged prices are read again, and
  every price is read again within 30 days. `checked_on` is the day a person read the price, `still_on_page_on` the
  day the check last found it on the page.
- `price_usd_30_days` is the page's own monthly price, or a supply price divided to 30 days when
  `price_is_calculated` is `yes`.

## Interactive cost matcher and side-by-side clinic comparisons

- [2027 Menopause HRT Cost Matcher](https://menocost.com/matcher): match cash vs. insurance options across estradiol pills, patches, gels, vaginal estrogen, combined HRT, and direct-access hormone lab panels by state.
- [Midi vs Alloy vs Evernow vs Winona (16 Clinics Compared)](https://menocost.com/costs/midi-vs-alloy-vs-evernow-vs-winona) and [all 268 side-by-side clinic comparisons](https://menocost.com/services/compare), including [CoreAge Rx vs Midi](https://menocost.com/services/compare/coreage-rx-vs-midi-health), [Forva Health vs Midi](https://menocost.com/services/compare/forva-health-vs-midi-health), [Midi vs Pallas Health](https://menocost.com/services/compare/midi-health-vs-pallas-health), [Found vs Midi](https://menocost.com/services/compare/found-vs-midi-health), [Midi vs Sesame](https://menocost.com/services/compare/midi-health-vs-sesame), and [Midi vs Reboost](https://menocost.com/services/compare/midi-health-vs-reboost).
- [Online Perimenopause Treatment Cost (2027)](https://menocost.com/costs/perimenopause-treatment-online), [Cash Pharmacy HRT Costs](https://menocost.com/pharmacy-costs), and [Year-End FSA & HSA Menopause HRT Guide](https://menocost.com/costs/fsa-year-end).
- [Online HRT Cost for 2027 Deductible Reset](https://menocost.com/costs/hrt-2027-cost-and-deductible-reset) and [New Year 2027 Online HRT & Menopause Deals](https://menocost.com/costs/new-year-hrt-deals-2027) (verified codes Reboost15, MENOCOST, MENOCOST10, plus $0-fee HSA options).
- [Self-Ordered Hormone Blood Test Prices Without Insurance (153 Tests, 8 Labs)](https://menocost.com/lab-tests) including [CalaDX (48 states incl. NY & NJ, code MENOCOST 10% off)](https://menocost.com/lab-tests/caladx-hormone-test-prices), [Vitals Vault Quest Panels](https://menocost.com/services/vitals-vault), and [2027 Prescription Estriol Face Cream Cost](https://menocost.com/costs/estrogen-face-cream-cost).

## Ask an AI assistant: the price server (MCP)

The same records answer AI assistants through a public, read-only [Model Context Protocol](https://modelcontextprotocol.io)
server. No key, no sign-up. Add it to any MCP client that takes a remote server:

```json
{ "mcpServers": { "menocost": { "type": "http", "url": "https://menocost.com/api/mcp" } } }
```

It is listed in the Official MCP Registry as `com.menocost/menopause-prices`. Its tools:

- `find_menopause_treatment_prices`: US online services' prices for one menopause treatment, lowest 30-day cost first (a membership charged on top included).
- `find_menopause_service_prices`: Every published menopause treatment price of one US online service (Midi Health, Alloy, Winona, Evernow, Hone Health and others), lowest first, with its fees, insurance and the page each was read on.
- `find_menopause_pharmacy_cash_prices`: What a menopause medicine costs at a cash pharmacy without insurance, with a prescription: Mark Cuban Cost Plus Drugs' own published prices for the brand and its generic (estradiol tablets, patches, gel, vaginal cream, inserts and ring, progesterone, Prempro, Activella, Premarin, paroxetine 7.5 mg), a pharmacy membership whose own list names the medicine and who may join it (Amazon Pharmacy RxPass for estradiol tablets), and for brands Cost Plus does not sell, what US pharmacies pay (CMS NADAC) and the maker's savings program.
- `menopause_boxed_warning_status`: Where the current FDA labels of menopause hormone therapy stand on the boxed warning FDA asked makers to change on 10 Nov 2025, as FDA's label database (openFDA) reads today: per treatment, how many makers' labels carry the updated (endometrial-only) warning, none, or the full warning with cardiovascular and dementia language, and each label's brand, maker, route and date.
- `menopause_fda_actions`: FDA's approvals, generic approvals, label changes and safety notices for menopause treatments (estradiol, conjugated estrogens, progesterone, Veozah, Lynkuet, paroxetine 7.5 mg), newest first, each dated with its source, read from FDA's records each day.
- `menopause_pharmacy_cost_nadac`: What US retail pharmacies pay per unit for a menopause medicine and each of its strengths and brands, from CMS's weekly NADAC survey (newest week, and the week before when it moved).
- `menopause_public_payers`: What Medicaid paid per prescription (CMS State Drug Utilization Data, newest four quarters) and what Medicare drug plans paid per claim (CMS Part D Prescribers by Geography and Drug, newest year) for a menopause treatment, nationally or in one US state, with each drug's Medicare spending per unit over five years, and how many 2027 Medicare drug plans list the medicine, company by company, with what 30 days usually cost on them.
- `list_menopause_treatments`: Every menopause treatment this site keeps a price list for, with its lowest 30-day cost, how many prices it has and its page.
- `match_hrt_cost_2027`: Deterministic 2027 menopause HRT cost matcher for one treatment (estradiol-patch, estradiol-gel, progesterone, fezolinetant, vaginal-estrogen), coverage (commercial, medicare, uninsured), and two-letter US state code (e.g.
- `calculate_hrt_cash_vs_insurance_2027`: Calculates 12-month US cash telehealth or direct lab panel cost versus 2027 commercial insurance deductible/copay or Medicare Part D ($700 max deductible, $2,400 annual OOP cap), plus what an FSA balance covers and marginal tax-bracket pre-tax savings by state.
- `find_state_hrt_telehealth_2027`: Returns state-verified US online menopause HRT clinic counts, lowest 30-day cash telehealth prices, strict NY/NJ/RI direct-access clinical lab gating status, CMS Medicaid/Medicare figures, and the pre-filled 2027 calculator URL for any US state (including top 12 hubs: CA, TX, FL, NY, IL, PA, OH, GA, NC, WA, AZ, NJ).
- `match_hrt_formulation_fsa_2027`: Matches primary menopause symptoms, preferred delivery form (patch, gel, pill, cream, or non-hormonal), US state, federal tax bracket, and FSA or HSA balance to true monthly, 12-month all-in, and after-tax cash clinic totals (with strict NY/NJ/RI lab gating and authorized checkout codes only).
- `screen_menopause_symptoms_hrt_2027`: Takes up to 3 menopause symptoms, age bracket, US state, and payment preference (cash, high-deductible insurance, or Medicare Part D) and returns matched Rx tracks, whether baseline blood work is recommended or optional (with strict NY/NJ/RI direct-lab gating), state-eligible cash clinics, and pre-filled screener URL.

## License and citation

Creative Commons Attribution 4.0 International (CC BY 4.0): free to share and adapt, with credit. Cite it as:

> MenoCost.com, US online menopause treatment prices, https://menocost.com/data

Archived versions with a DOI are on [Zenodo](https://doi.org/10.5281/zenodo.24293626); the same data is on
[Hugging Face](https://huggingface.co/datasets/menocost/us-menopause-treatment-prices). A report on these prices,
*What US online menopause services charge for hormone therapy* (November 2026), is
[doi:10.5281/zenodo.24558133](https://doi.org/10.5281/zenodo.24558133).

Prices change: before acting on one, open the service's page in `source_url`. Nothing here is medical advice.
