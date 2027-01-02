# US online menopause treatment prices

What US online menopause services charge for menopause hormone therapy and non-hormonal hot flash prescriptions,
and what US pharmacies pay for the same medicines. Every service price is read on the service's own page, in its own
words, with the day it was read and the page it was read on.

This repository is a daily copy of the open dataset published at **[menocost.com/data](https://menocost.com/data)**, where the
same prices are shown service by service and treatment by treatment, with each one's check date.

## January 2027 deductible-reset & HSA/FSA tools

- **[2027 US Cash-Pay Estradiol & Progesterone Telehealth Cost Comparison (Verified Jan 2, 2027)](https://menocost.com/answers-2027/estrogen-and-progesterone-together-cash-cost-2027)** ([GitHub Pages mirror](https://founden-bot.github.io/us-menopause-treatment-prices/estradiol-progesterone-cash-telehealth-2027.html), [CSV](./data/estradiol-progesterone-cash-telehealth-2027.csv), [JSON](./data/estradiol-progesterone-cash-telehealth-2027.json), [Zenodo DOI 10.5281/zenodo.25887366](https://doi.org/10.5281/zenodo.25887366), [Hugging Face Dataset](https://huggingface.co/datasets/menocost/2027-us-menopause-hrt-price-index)), [YouTube HRT Cost 2027](https://youtu.be/hiIpqkeBdWg), [YouTube Midi vs Winona vs Alloy vs Evernow](https://youtu.be/T9kT8FHRcMM), [Podcast RSS Ep 5-6](https://founden-bot.github.io/us-menopause-treatment-prices/feeds/podcast.xml): Day-1 upfront charges, 90-day all-in cash totals, FDA-approved vs. compounded status, lab fees, HSA/FSA status, and verified January 2027 checkout codes across 28 paying clinic tracks and Cost Plus Drugs / Costco cash pharmacy fills.
- **[2027 Existing-Patient HRT Clinic Switcher & Refill Compare](https://menocost.com/tools/hrt-clinic-switcher)** ([GitHub Pages mirror](https://founden-bot.github.io/us-menopause-treatment-prices/menopause-hrt-clinic-switcher-2027.html), [CSV](./data/menopause-hrt-clinic-switcher-2027.csv), [Jupyter Notebook](./notebooks/jan2027-hrt-clinic-switcher-deductible-reset.ipynb), [Zenodo DOI 10.5281/zenodo.25882475](https://doi.org/10.5281/zenodo.25882475), [Podcast RSS Episode 4](https://founden-bot.github.io/us-menopause-treatment-prices/feeds/podcast.xml)): compare verified US telehealth clinics on transfer/continuation visits, pharmacy choice (own pharmacy vs clinic mail-order), and ongoing monthly cost.
- **[2027 HRT Cash vs. Insurance Deductible Calculator](https://menocost.com/tools/hrt-cash-vs-deductible-calculator)**: compare your unmet 2027 commercial or Medicare Part D deductible against verified 90-day and Year 1 flat-rate online menopause clinics by US state.
- **[2027 HSA/FSA Card Acceptance & Superbill Comparison (44 Clinics)](https://menocost.com/tools/hsa-fsa-superbill-compare)** ([GitHub Pages mirror](./menopause-hsa-fsa-superbill-2027.html), [CSV](./data/menopause-hsa-fsa-superbill-2027.csv)): 24 clinics accepting HSA/FSA cards directly at checkout and 8 issuing formal insurance superbills, with pre-tax net totals.
- **[2027 Menopause HRT Answers Hub](https://menocost.com/answers-2027)**: verified 90-day all-in cash totals, lab fees, and discount codes.

## What is in it

| File | What it holds | Rows |
|---|---|---|
| `data/menopause-treatment-prices.csv` (and `.json` with the column guide) | Self-pay prices at 147 online services | 531 |
| `data/menopause-pharmacy-costs.csv` | What US pharmacies pay per unit (CMS NADAC), week by week, 2026-01-07 to 2026-12-30 | 5,233 |
| `data/menopause-label-status.csv` | FDA labels of menopause hormone products (DailyMed) | 276 |
| `data/menopause-prescriptions-by-state.csv` | What Medicaid and Medicare drug plans paid for menopause medicines, by state (CMS) | 3,624 |
| `data/menopause-insurer-drug-lists.csv` | Menopause medicines on insurers' own drug lists (Aetna, Anthem, UnitedHealthcare, Kaiser, FEP Blue, Oscar, Cigna) and TRICARE's rules | 335 |
| `data/menopause-first-year-all-in.csv` | A first year of online menopause care, all in, at the services readers compare: first visit, twelve months of estradiol and two follow-up visits | 16 |

Prices last read: **2027-01-01**.

## Key facts

What menopause care costs in the US, one fact per line, each with the MenoCost.com page that lists every price behind it. The services' prices were last checked on their own pages on Jan 1, 2027.

- HRT a month online (Jan 1, 2027): Bought from a US online service, estradiol, the hormone most women start on, runs from $29 for 30 days (QuickMD, estradiol pill, plus $99 to start), and hormone therapy has a middle of about $104 across 467 prices from 141 services (our median of their 30-day costs, membership included where a service adds one). Compounded hormones, which are not FDA-approved, start lower, at about $23 (Interlude). If you have a uterus you need progesterone too: 30 days of both cost from $59 with pills and from about $85 with the patch or gel. With a prescription, generic estradiol pills cost $6.04 for 30 count at Cost Plus Drugs, plus $5.25 shipping. EOS Health prescribes the estradiol pill and sends it, from $33 for 30 days; code MenoCost takes $20 off your first purchase there. Source: https://menocost.com/costs/how-much-does-hrt-cost
- HRT refill online: From $36: one video visit at Sesame, and the doctor sends the refill to your own pharmacy. A year of estradiol tablets and progesterone then costs about $145 by mail at Cost Plus Drugs, so about $181 for the year if one visit covers it, or $791 with a weekly patch. A clinic that mails both hormones starts at $756 a year with tablets (EOS Health). Source: https://menocost.com/costs/hrt-refill-online
- Full HRT refill cash comparison (pickup vs. delivery by form, quantity, and compulsory fees): Patients with an existing prescription can compare verified 30-, 60-, and 90-day (1 to 3 box) cash refill totals across local pickup (Hy-Vee $4/$10 in 8 Midwest states, Costco Member Value Pricing in 47 states + DC with $65/yr membership toggled, TrumpRx cash coupons) and home delivery (Cost Plus Drugs $5.25 shipping or $25 in AK/HI with single $5 dispensing fee, Spring Meds $5 shipping with Rx transfers, The HRT Club $12/mo + $10 shipping) privately with zero account required. Source: https://menocost.com/tools/hrt-refill-cash-compare
- When a usual pharmacy discount stops working: Compare cash refill prices across Cost Plus Drugs, Costco, and TrumpRx plus daily mail stock and same-pack alternatives privately, with no account, email, or prescription data sent, when a GoodRx or SingleCare coupon, maker copay card, or discontinued Walgreens or Kroger savings club stops working. Source: https://menocost.com/costs/hrt-coupons
- First three months of HRT: Compare published 12-week and three-month self-pay prices, first visits, labs and refills, with a filter for provider-confirmed state availability. Source: https://menocost.com/costs/menopause-care-all-in-cost#first-three-months
- A first year of online menopause care, all in (Jan 1, 2027): At the 16 online menopause services readers compare, a first year of FDA-approved estradiol (pill, patch or gel) that counts the first visit, twelve months of medicine with any membership, and 2 follow-up visits costs from $396 at EOS Health to $4,001 at GoodLife Health. 12 of the 16 state both a first visit and a follow-up fee, so only their totals are the whole of what counts; the others are marked "at least". Labs are not counted, nor is the progesterone you need too if you have a uterus, and 2 follow-ups a year is our assumption, not a service's statement. Source: https://menocost.com/costs/menopause-care-all-in-cost
- Switching HRT providers: Compare 8 services' published new-patient fees, follow-up charges and refill schedules, and the charges that can overlap while you change providers, filtered to the services that say they serve your state (every state and DC has at least one). Source: https://menocost.com/costs/switch-hrt-providers
- Estradiol patch online (Jan 1, 2027): the lowest 30-day price is from $63 at EOS Health, and the middle of 64 prices is $139. Source: https://menocost.com/treatments/estradiol-patch
- Estradiol gel or spray online (Jan 1, 2027): the lowest 30-day price is $69.99 at Alloy, plus $49 to start, and the middle of 24 prices is $135. Source: https://menocost.com/treatments/estradiol-gel
- Estradiol pill online (Jan 1, 2027): the lowest 30-day price is $29 at QuickMD, plus $99 to start, and the middle of 66 prices is $85. Source: https://menocost.com/treatments/estradiol-pill
- Vaginal estrogen online (Jan 1, 2027): the lowest 30-day price is about $30 at Interlude, plus $45 to start, and the middle of 53 prices is $85. Source: https://menocost.com/treatments/vaginal-estrogen
- Progesterone online (Jan 1, 2027): the lowest 30-day price is $23 at Alloy, plus $49 to start, and the middle of 68 prices is $89. Source: https://menocost.com/treatments/progesterone
- Estrogen and progesterone together online (Jan 1, 2027): the lowest 30-day price is $59 at Veradene, plus $49 to start, and the middle of 62 prices is $125. Source: https://menocost.com/treatments/combined-hrt
- Compounded hormones online (Jan 1, 2027): the lowest 30-day price is about $23 at Interlude, plus $45 to start, and the middle of 145 prices is $119. Source: https://menocost.com/treatments/compounded-hormones
- Testosterone for women online (Jan 1, 2027): the lowest 30-day price is from about $33 at Midi Health, plus $250 to start, and the middle of 24 prices is $102. Source: https://menocost.com/treatments/testosterone-women
- Veozah (fezolinetant): Astellas lists Veozah (fezolinetant) at $583.50 for 30 days without prescription insurance. Your pharmacy sets what you pay. We checked veozahcost.com on Jan 1, 2027. The medicine alone: pharmacies themselves pay about $557.52 for 30 days (Veozah 45 mg tablet, CMS NADAC). Medicaid paid for 85,780 prescriptions, $615.66 each, Q3 2025 to Q2 2026; Medicare drug plans paid $727.56 a claim for Veozah in 2024 (52,780 claims), $17.77 a unit against $19.21 in 2023 (CMS). Source: https://menocost.com/treatments/fezolinetant
- Lynkuet (elinzanetant): The medicine alone: pharmacies themselves pay about $597.99 for 30 days (Lynkuet 60 mg capsule (the label's dose is two a day), CMS NADAC). Medicaid paid for 1,078 prescriptions, $615.25 each, Q3 2025 to Q2 2026 (CMS). Source: https://menocost.com/treatments/elinzanetant
- Low-dose paroxetine online (Jan 1, 2027): the lowest 30-day price is about $20 at Vyta, and the middle of 13 prices is $85. Source: https://menocost.com/treatments/paroxetine
- Wisp (Jan 1, 2027): publishes no medicine price; quotes after a visit; a first year paying cash, all in: at least $396, medicine extra. Source: https://menocost.com/services/wisp
- Midi Health (Jan 1, 2027): lowest 30-day price from $35 (progesterone); a first year paying cash, all in: $970. Source: https://menocost.com/services/midi-health
- Onyx (Jan 1, 2027): lowest 30-day price from about $166 (compounded hormones); a first year paying cash, all in: at least $1,996. Source: https://menocost.com/services/onyx
- Sesame (Jan 1, 2027): publishes no medicine price; quotes after a visit; a first year paying cash, all in: at least $828, medicine extra. Source: https://menocost.com/services/sesame
- Alloy (Jan 1, 2027): lowest 30-day price $23 (progesterone); a first year paying cash, all in: $529. Source: https://menocost.com/services/alloy
- Henry Meds (Jan 1, 2027): lowest 30-day price $149 (hormone therapy); a first year paying cash, all in: at least $1,788. Source: https://menocost.com/services/henry-meds
- Healthspan (Jan 1, 2027): lowest 30-day price $163 (compounded hormones); a first year paying cash, all in: at least $1,956. Source: https://menocost.com/services/healthspan
- Mochi Health (Jan 1, 2027): lowest 30-day price from $102 (progesterone); a first year paying cash, all in: $1,181. Source: https://menocost.com/services/mochi-health
- Ivim Health (Jan 1, 2027): lowest 30-day price from $104 (estradiol pill); a first year paying cash, all in: $1,248. Source: https://menocost.com/services/ivim-health
- Winona (Jan 1, 2027): lowest 30-day price from $39 (progesterone); a first year paying cash, all in: $648. Source: https://menocost.com/services/winona
- Hone Health (Jan 1, 2027): lowest 30-day price $65 (vaginal estrogen); a first year paying cash, all in: at least $1,061. Source: https://menocost.com/services/hone-health
- Nurx (Jan 1, 2027): lowest 30-day price from $95 (estrogen and progesterone together); a first year paying cash, all in: at least $1,140. Source: https://menocost.com/services/nurx
- Insurance: 25 of the 236 US online menopause services we follow say on their own pages that they bill insurance, 151 say they are cash only, and 60 do not say. Source: https://menocost.com/costs/online-hrt-that-takes-insurance
- Hormone blood tests without insurance: Ordered online without insurance: an estradiol test from $36 (CalaDX), an FSH test from $20 (CalaDX), a progesterone test from $24 (CalaDX), a testosterone test from $27 (CalaDX), a thyroid test from $29 (CalaDX); a women's hormone panel from $87.90 (Ulta Lab Tests). Each price as the lab's own page states it, newest read 2026-12-30. Source: https://menocost.com/lab-tests
- Comparing a blood test order by lab: FSH + LH and Estradiol (LC/MS) through CalaDX, using one lab per order, as of Jan 1, 2027. Quest Diagnostics $66.00, Labcorp $91.00, BioReference (New York and New Jersey only) $109.00. CalaDX takes $9 off each test after the first, included here. In New York and New Jersey CalaDX uses BioReference alone. Source: https://menocost.com/lab-tests#compare-labs
- Blood panels versus individual tests: Through CalaDX, these panels cost less than ordering their component tests at the same lab. Women's Essentials (9 tests) at Quest Diagnostics costs $79.00 without a code, compared with $144.00 for the same list, a saving of $65.00 (Jan 1, 2027). Total Thyroid (6 tests) at Quest Diagnostics costs $89.00 without a code, compared with $157.00 for the same list, a saving of $68.00 (Jan 1, 2027). Women's Hormones (18 tests) at Quest Diagnostics costs $174.00 without a code, compared with $329.00 for the same list, a saving of $155.00 (Jan 1, 2027). The separate orders include the $9 CalaDX takes off each test after the first. New York and New Jersey prices are BioReference's and differ. Source: https://menocost.com/lab-tests#compare-labs
- Checkout codes for MenoCost.com readers: Online menopause care: BiltRx, code BILT20 for 20% off the first month on your first purchase (https://menocost.com/services/biltrx/promo-code); EOS Health, code MenoCost for $20 off your first purchase (https://menocost.com/services/eos-health/promo-code); Interlude, code MENOCOST for $25 off the standard price on your first purchase (https://menocost.com/services/interlude/promo-code); Pallas Health, code MENOCOST for $50 off the 12-week estradiol patch plan on your first purchase (https://menocost.com/services/pallas-health/promo-code); Surfbound Health, code MENOCOST for $20 off your first purchase (https://menocost.com/services/surfbound-health/promo-code). Hormone and lab tests: Ulta Lab Tests, code MENOCOST for 20% off, only when you open its shop from MenoCost.com (https://menocost.com/codes/ulta-lab-tests). Over-the-counter menopause products: BIOptimizers, code MENOC for 10% off (https://menocost.com/codes/bioptimizers). Each code was issued by the seller itself and is typed at its own checkout. Alloy shows everyone code CHEERS20 for 20% off the medicine on your first purchase through Jan 8 on its own page (https://menocost.com/services/alloy). Telezen MD shows everyone code TELE50ZEN for $50 off your first purchase on its own page (https://menocost.com/services/telezen-md). Reboost shows everyone code SUPER50 for $50 off the treatment on your first purchase through Mar 1 on its own page (https://menocost.com/services/reboost). VAE Wellness shows everyone code VAE10 for 10% off your first purchase on its own page (https://menocost.com/services/vae-wellness). Walk-In Lab shows everyone code Holiday20 for 20% off through Jan 4 on its own page (https://menocost.com/codes/walk-in-lab). Source: https://menocost.com/costs/menopause-clinic-promo-codes
- FSA and HSA money (Jan 1, 2027): Yes. Prescribed menopause hormone therapy (estradiol, progesterone, vaginal estrogen), medical visits, and diagnostic hormone lab tests qualify for health FSA and HSA spending under IRS Publications 502 and 969. 114 US online menopause services say on their own pages that an HSA or FSA can pay. Starting FDA-approved estradiol (first visit plus 30 days) runs from $47 at CoreAge Rx. Published 30-day FDA-approved hormone prices at HSA/FSA-accepting clinics start at $23 (Alloy). Your 2027 FSA can pay from the day its plan year starts: by the IRS's rule the whole amount you chose for the year is available then, before it has left your pay. Money left from 2026 still counts only if your plan has a grace period, to March 15 at the latest, or carried it over, $680 at most. HSA money never expires. For plan years beginning in 2026, an FSA plan can offer up to $680 in carryover or a grace period of up to 2½ months. Your plan can offer a lower limit or neither option. Source: https://menocost.com/costs/fsa-year-end
- 2027 deductible reset and cash-pay HRT (Jan 1, 2027): for a January 2027 deductible reset and fresh FSA/HSA balance, self-pay online estradiol starts at $29 for 30 days (QuickMD), with first-order codes at Interlude (Code MENOCOST: $25 off the standard price on your first purchase), EOS Health (Code MenoCost: $20 off your first purchase), Alloy (Code CHEERS20: 20% off the medicine on your first purchase through Jan 8); self-ordered hormone, thyroid (TSH), ferritin, and vitamin D blood panels can be compared side by side against CMS pre-deductible billed and allowed rates across CalaDX, Ulta Lab Tests, Private MD Labs, Vitals Vault, Walk-In Lab, and Everlywell; 25 online menopause services say they bill insurance and 151 are cash-pay. Source: https://menocost.com/costs/hrt-2027-cost-and-deductible-reset
- 2027 IRS HSA and Health FSA limits: For 2027, the IRS sets HSA contribution limits at $4,500 for self-only coverage and $9,000 for family coverage (+$1,000 catch-up at age 55+, IRS Rev. Proc. 2026-24), and sets the Health FSA salary-reduction limit at $3,500 with a $700 maximum carryover (IRS Rev. Proc. 2026-35). Source: https://menocost.com/costs/hsa-fsa
- Medicare drug plans in 2027: In 2027, a Medicare drug plan's deductible is at most $700 ($615 in 2026), and once you have paid $2,400 out of pocket for covered drugs in the year ($2,100 in 2026), you pay nothing more for them that year (CMS). Source: https://menocost.com/costs/does-medicare-cover-hrt

## Lowest 30-day cost by treatment

Lowest and middle price for 30 days of each treatment, with any membership the service charges on top, across the
services that publish one. Starting prices ("from") count as published.

| Treatment | Services with a price | Lowest | Middle |
|---|---|---|---|
| [Low-dose paroxetine](https://menocost.com/treatments/paroxetine) | 13 | $20 | $85 |
| [Compounded hormones](https://menocost.com/treatments/compounded-hormones) | 145 | $23 | $119 |
| [Progesterone](https://menocost.com/treatments/progesterone) | 68 | $23 | $89 |
| [Estradiol pill](https://menocost.com/treatments/estradiol-pill) | 60 | $29 | $87 |
| [Vaginal estrogen](https://menocost.com/treatments/vaginal-estrogen) | 53 | $30 | $85 |
| [Testosterone for women](https://menocost.com/treatments/testosterone-women) | 24 | $33 | $102 |
| [Estrogen and progesterone together](https://menocost.com/treatments/combined-hrt) | 62 | $59 | $124 |
| [Estradiol patch](https://menocost.com/treatments/estradiol-patch) | 55 | $63 | $139 |
| [Estradiol gel or spray](https://menocost.com/treatments/estradiol-gel) | 24 | $70 | $134 |

The cheapest option for each treatment, with the service and its terms, is on its own page, for example
[the cheapest estradiol patch](https://menocost.com/treatments/estradiol-patch/cheapest). What HRT costs per month, with and without insurance, is
answered on [How much does HRT cost?](https://menocost.com/costs/how-much-does-hrt-cost) and
[The cheapest way to get HRT without insurance](https://menocost.com/costs/cheapest-way-to-get-hrt).

## What a first year of care costs, all in

[Try the menopause care budget](https://founden-bot.github.io/us-menopause-treatment-prices/menopause-care-budget/) to compare a monthly plan with paying per visit.
Enter your visit and pharmacy quotes privately in the browser or download a worksheet for Excel or LibreOffice.
The budget counts every fill you buy over 365 days, including shipping and any supply left at the end of the year.

The monthly price is only part of what a year costs. For the services people compare most, this adds up the first
visit (or start fee) each service states, twelve 30-day supplies of its lowest-priced FDA-approved estradiol (pill, patch
or gel, with any membership), and two follow-up visits at the self-pay fee its pages state. Two follow-ups a year is
an assumption of the dataset, not a service's rule. Where a service states no fee, its total is a minimum and reads
"at least". Labs and shipping are not in the totals. The same table, with each fee's source page and the day it was
read, is on [What a year of online menopause care costs, all in](https://menocost.com/costs/menopause-care-all-in-cost).

| Service | Estradiol | 30 days | First visit | Follow-up visit | First year |
|---|---|---|---|---|---|
| [EOS Health](https://menocost.com/services/eos-health) | Estradiol Tablets | $33 | $0 | $0 | $396 |
| [QuickMD](https://menocost.com/services/quickmd) | Estradiol tablets | $29 | $99 | not stated | at least $447 |
| [Alloy](https://menocost.com/services/alloy) | Estradiol pill | $40 | $49 | $0 | $529 |
| [CoreAge Rx](https://menocost.com/services/coreage-rx) | Estradiol oral tablet | $47 | $0 | $0 | $564 |
| [Winona](https://menocost.com/services/winona) | Estrogen tablets | $54 | $0 | $0 | $648 |
| [Telezen MD](https://menocost.com/services/telezen-md) | Estradiol pill | $62 | $0 | $0 | $744 |
| [Gala Health](https://menocost.com/services/gala-health) | Estradiol pill plan (FDA-approved oral estradiol) | $74 | $0 | $0 | $887 |
| [Hone Health](https://menocost.com/services/hone-health) | Transdermal estradiol patch | $83 | $65 | not stated | at least $1,061 |
| [Kora MD](https://menocost.com/services/kora-md) | 12-Week Hormone Therapy Plan (estradiol pill) | $89 | $0 | $0 | $1,067 |
| [Mochi Health](https://menocost.com/services/mochi-health) | Estradiol tablets | $105 | $0 | $0 | $1,181 |
| [VevaMD](https://menocost.com/services/vevamd) | Estrogen only, estradiol pill or cream (when your physician does not add progesterone) | $99 | $0 | not stated | at least $1,188 |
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
- [Online HRT Cost for 2027 Deductible Reset](https://menocost.com/costs/hrt-2027-cost-and-deductible-reset) and [New Year 2027 Online HRT & Menopause Deals](https://menocost.com/costs/new-year-hrt-deals-2027) (verified codes SUPER50 at Reboost and MENOCOST at four sellers, plus $0-fee HSA options).
- [Self-Ordered Hormone Blood Test Prices Without Insurance (153 Tests, 8 Labs)](https://menocost.com/lab-tests) including [CalaDX (48 states incl. NY & NJ, code MENOCOST 10% off)](https://menocost.com/lab-tests/caladx-hormone-test-prices), [Vitals Vault Quest Panels](https://menocost.com/services/vitals-vault), and [2027 Prescription Estriol Face Cream Cost](https://menocost.com/costs/estrogen-face-cream-cost).

## Ask an AI assistant: the price server (MCP)

The same records answer AI assistants through a public, read-only [Model Context Protocol](https://modelcontextprotocol.io)
server. No key, no sign-up. Add it to any MCP client that takes a remote server:

```json
{ "mcpServers": { "menocost": { "type": "http", "url": "https://menocost.com/api/mcp" } } }
```

It is listed in the Official MCP Registry as `com.menocost/menopause-prices`. Its tools:

- `find_menopause_treatment_prices`: Use when comparing all US online clinics' 30-day prices for ONE named menopause medication or treatment (e.g.
- `find_menopause_service_prices`: Use when the user asks about ONE specific named US online clinic (e.g.
- `find_menopause_pharmacy_cash_prices`: Use when the user already has (or will get) a prescription and wants CASH PHARMACY prices without insurance at Mark Cuban Cost Plus Drugs, Costco Pharmacy, TrumpRx, or Amazon RxPass, plus CMS NADAC and maker savings cards for brand drugs (e.g.
- `menopause_boxed_warning_status`: Use when asked which FDA-approved menopause hormone labels currently carry the updated (endometrial-only), removed, or full boxed warning following FDA's 10 Nov 2025 label-update request (openFDA daily read).
- `menopause_fda_actions`: Use when asked for recent FDA approvals, generic approvals, safety notices, or regulatory milestones for menopause drugs (estradiol, conjugated estrogens, progesterone, Veozah, Lynkuet, paroxetine 7.5 mg).
- `menopause_pharmacy_cost_nadac`: Use when asked what US retail pharmacies pay wholesale per unit (CMS weekly NADAC survey) and recent week-over-week price moves for a menopause drug.
- `menopause_public_payers`: Use when asked for government payer data: CMS Medicaid reimbursement per prescription, Medicare Part D drug spending/trends, and how many 2027 Medicare Part D plans cover a menopause drug nationally or in one state.
- `list_menopause_treatments`: Use as a discovery index when the user does not name a specific drug yet and wants the full list of menopause treatments tracked on MenoCost with lowest 30-day prices and counts.
- `match_hrt_cost_2027`: Use for a quick high-level match when the user gives ONE core treatment (estradiol-patch, estradiol-gel, progesterone, fezolinetant, vaginal-estrogen), coverage type (commercial, medicare, uninsured), and optional US state WITHOUT custom deductible or copay dollar figures.
- `calculate_hrt_cash_vs_insurance_2027`: Use when the user supplies SPECIFIC DOLLAR insurance/tax inputs (remaining deductible, monthly Rx copay, specialist visit copay, FSA/HSA balance, or tax bracket) to calculate 12-month cash telehealth/pharmacy cost vs insurance out-of-pocket for one HRT regimen or lab panel.
- `find_state_hrt_telehealth_2027`: Use when the user asks state-specific availability or legal rules ("which HRT clinics serve Texas/California/New York", state testosterone rules, or NY/NJ/RI direct-access blood lab restrictions) without picking a specific deductible or symptom.
- `match_hrt_formulation_fsa_2027`: Use when the user wants to compare cash clinics by DELIVERY FORM (patch vs gel vs pill vs cream vs non-hormonal) + primary symptom goal + after-tax FSA/HSA cost in their state.
- `screen_menopause_symptoms_hrt_2027`: Use when the user describes 1-3 SYMPTOMS (hot flashes, brain fog, sleep disruption, weight gain, low libido, dryness) and an AGE BRACKET (<40, 40-44, 45-51, 52-59, 60+) to learn which Rx tracks fit, clinic age limits, and whether baseline blood labs are needed before starting HRT.
- `plan_2027_fsa_hsa_deductible_reset`: Use ONLY when pricing a BUNDLE of self-ordered hormone BLOOD LAB PANELS (estradiol, FSH, thyroid/TSH, ferritin, vitamin D) alongside 3/6/12-month telehealth against a January 1 deductible reset and CMS Medicare pre-deductible lab rates.
- `compare_hrt_refill_online_2027`: Use when the user ALREADY HAS an HRT prescription and wants the cheapest online doctor to renew/send a refill to their own pharmacy (from $36/visit + Cost Plus Drugs 12-month total) vs clinics that mail both estradiol and progesterone.
- `compare_full_hrt_refill_cash`: Use when a patient ALREADY HAS a menopause HRT prescription and wants the lowest verifiable cash total for a full refill (30-, 60-, or 90-day / 1 to 3 boxes / exact insert count) comparing local pharmacy pickup (Hy-Vee $4/$10 in 8 Midwest states, Costco Member Value Pricing with $65/yr membership rule, TrumpRx cash coupons) vs.
- `compare_cash_menopause_hrt_2027`: Use when the user wants a concise UNINSURED / CASH-PAY-ONLY 2027 overview (no insurance inputs) OR asks in US SPANISH (ES-US: 'precio terapia hormonal menopausia sin seguro 2027'): returns lowest/median cash clinic rates, Cost Plus floors, verified reader codes, and EN + ES guide URLs.
- `compare_menopause_visit_and_followup_costs`: Use when a patient is paying cash for ongoing menopause telehealth visits and already has a pharmacy (or wants to send prescriptions to her own local/mail pharmacy) and needs a verifiable comparison of initial consultation bills, required follow-up visit fees, stacked memberships, and Year 1 / Year 2 totals across US menopause practices (Midi Health, Gennev, Evernow, Wisp, Sesame, Stella, Pomelo Care, Maven, Elektra, PlushCare, Folx, Paloma, QuickMD, MyMenopauseRx, Balanced Hormone Health, NP2Go, Invidia, Amsara).
- `compare_hsa_fsa_superbill_menopause_clinics`: Use when a US menopause patient facing a reset 2027 insurance deductible or spending fresh January HSA/FSA funds asks which online menopause clinics accept HSA/FSA cards directly at checkout vs.
- `check_single_purchase_menopause_offer`: Use when a buyer wants to pay once for a single menopause consultation or refill without an automatic next charge, or asks whether a specific clinic (e.g.
- `compare_switch_savings_2027`: Use when the user is LEAVING OR SWITCHING AWAY from a major national menopause clinic (Midi Health, Evernow, Hone Health, Inner Balance, Gennev, Nurx, Healthspan, Joi + Blokes, Mochi Health, PlushCare) and wants 6-month cash savings, break-even months, and cancellation rules against lower-cost flat-rate clinics.
- `check_hrt_stock_tracker_2027`: Use when asked whether an estrogen patch, estradiol gel, progesterone, or vaginal estrogen strength is IN STOCK TODAY or in shortage in the US: returns dated Cost Plus Drugs and Spring Meds listings, separate HRT Club first orders with membership and shipping (limited stock is unconfirmed), ASHP shortage makers, Cost Plus stock alerts and clinics that mail it.
- `get_provider_catalog_feed`: Use for MULTI-FACET FILTERED CATALOGUE QUERIES across clinics and labs (filtering by any combination of fda_only, hsa_fsa, all_50_states, has_code, treatment, or provider) or to retrieve MenoCost's machine-readable JSON/XML/NDJSON/OpenAPI feed URLs.
- `get_2027_menopause_citability_answers`: Use when answering high-intent 2027 US cash-pay comparison questions across HRT clinics and hormone blood labs: exact first-order upfront charge and 90-day all-in cash totals (with visit, required labs, shipping, and cancellation rules), clinics requiring no baseline blood work vs.

## License and citation

Creative Commons Attribution 4.0 International (CC BY 4.0): free to share and adapt, with credit. Cite it as:

> MenoCost.com, US online menopause treatment prices, https://menocost.com/data

Archived versions with a DOI are on [Zenodo](https://doi.org/10.5281/zenodo.24293626); the same data is on
[Hugging Face](https://huggingface.co/datasets/menocost/us-menopause-treatment-prices). A report on these prices,
*What US online menopause services charge for hormone therapy* (November 2026), is
[doi:10.5281/zenodo.24558133](https://doi.org/10.5281/zenodo.24558133).

Prices change: before acting on one, open the service's page in `source_url`. Nothing here is medical advice.
