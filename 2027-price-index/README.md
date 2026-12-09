# 2027 US HRT & Menopause Telehealth Price Index

Open, source-linked dataset of US menopause hormone therapy (HRT) and non-hormonal treatment prices heading into plan year 2027, compiled and maintained by **[MenoCost.com](https://menocost.com/)**.

Every clinic price, membership fee, pharmacy cash price, and lab panel price is read directly from the provider's own public pages and paired with its source URL and read date.

## Interactive Tools & Live Clinic Tables

- **2027 HRT Cost & Clinic Matcher:** [menocost.com/matcher](https://menocost.com/matcher) — filter US online menopause clinics by state, insurance/HSA-FSA, symptom profile, and preferred HRT format.
- **2027 Menopause & HRT Cost Guides (25 guides):** [menocost.com/costs/2027](https://menocost.com/costs/2027)
- **Live All-In First-Year Clinic Cost Table:** [menocost.com/costs/menopause-care-all-in-cost](https://menocost.com/costs/menopause-care-all-in-cost)
- **Live HRT Cost Comparison Hub:** [menocost.com/costs/how-much-does-hrt-cost](https://menocost.com/costs/how-much-does-hrt-cost)
- **Live Menopause Hormone Blood Panels & Test Kits:** [menocost.com/costs/menopause-test-cost](https://menocost.com/costs/menopause-test-cost)
- **Live Directory of All 155 US Services:** [menocost.com/services](https://menocost.com/services)
- **Public Remote MCP Server (9 read-only tools, no auth):** `https://menocost.com/api/mcp` (includes `match_hrt_cost_2027`)
- **Full LLM Documentation:** [menocost.com/llms-full.txt](https://menocost.com/llms-full.txt)

## Dataset Files

| File | Description | Rows |
|---|---|---|
| `2027-us-hrt-telehealth-prices.csv` | Verified self-pay HRT & non-hormonal prices across 77 US telehealth clinics (155 total services tracked), with required memberships, consult fees, insurance acceptance, and direct MenoCost clinic table links | 281 |
| `2027-us-hrt-pharmacy-cash-floors.csv` | Verified cash pharmacy floors (Mark Cuban Cost Plus Drugs, read 2026-12-05) for estradiol patches, pills, gel, micronized progesterone, and vaginal estrogen | 46 |
| `2027-medicare-part-d-benefit.csv` | CMS CY 2026 vs CY 2027 Medicare Part D statutory parameters (CY 2027 max deductible **$700**, annual out-of-pocket cap **$2,400**) | 2 |
| `2027-menopause-blood-panels.csv` | Verified direct-to-consumer menopause blood panels and home test kits (including Walk-In Lab, Everlywell, myLAB Box, and drugstore FSH strips) | 23 |
| `2027-us-hrt-price-index.json` | Unified JSON bundle containing all tables, summary metrics, and all 25 2027 guide URLs | 1 bundle |
| `datapackage.json` | Frictionless Tabular Data Package descriptor | 1 spec |

## Key 2027 Benchmarks

- **US Telehealth Coverage:** 155 US menopause/telehealth services indexed; 281 verified treatment-price rows across 77 clinics with published pricing.
- **Medicare Part D CY 2027 (CMS Final Announcement):** Standard maximum deductible rises to **$700** (up from $615 in 2026) and the annual out-of-pocket cap rises to **$2,400** (up from $2,100 in 2026 and $2,000 in 2025). See [Medicare Part D 2027 HRT & Veozah Cap Guide](https://menocost.com/costs/2027/medicare-part-d-2027-hrt-and-veozah-cap).
- **Direct-to-Consumer Lab Panels:** 23 verified menopause test kits and lab panels (from $1.25 drugstore FSH strips to $49–$120 physician-ordered blood panels at Walk-In Lab). See [Menopause Test & Hormone Panel Cost Table](https://menocost.com/costs/menopause-test-cost).

## Citation & License

Licensed under **CC-BY-4.0**. When citing or embedding figures, please link to **[MenoCost.com](https://menocost.com/matcher)** and cite the dataset DOI.

- **Zenodo Archival DOI:** [`10.5281/zenodo.24989617`](https://doi.org/10.5281/zenodo.24989617)
