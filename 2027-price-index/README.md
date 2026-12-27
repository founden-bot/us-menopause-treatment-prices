# 2027 US Menopause HRT & Care Live Market Price Index & Annual Cost Dataset

Open, source-linked dataset of US menopause hormone therapy (HRT), non-hormonal hot-flash prescriptions, CY 2027 Medicare Part D formulary shifts, direct-to-consumer hormone blood tests, and cash pharmacy floors heading into plan year 2027, compiled and maintained by **[MenoCost.com](https://menocost.com/)**.

Every clinic price, membership fee, visit fee, pharmacy floor, and lab panel price is read directly from the provider's own public pages and paired with its source URL and read date (last verified **2026-12-25**; **495/505** live clinic prices verified on providers' pages).

## Archival DOI, Releases & Interactive Hubs

- **Zenodo Archival DOI (with Executive PDF & full CSV/JSON bundle):** [10.5281/zenodo.25645193](https://doi.org/10.5281/zenodo.25645193) ([Zenodo Record](https://zenodo.org/records/25645193))
- **GitHub Release (`v2027.2.0`):** [https://github.com/founden-bot/us-menopause-treatment-prices/releases/tag/v2027.2.0](https://github.com/founden-bot/us-menopause-treatment-prices/releases/tag/v2027.2.0)
- **GitHub Pages Benchmark View:** [https://founden-bot.github.io/us-menopause-treatment-prices/2027-menopause-hrt-live-price-index.html](https://founden-bot.github.io/us-menopause-treatment-prices/2027-menopause-hrt-live-price-index.html)
- **Hugging Face 2027 Dedicated Dataset (7 Parquet-indexed configs):** [https://huggingface.co/datasets/menocost/2027-us-menopause-hrt-price-index](https://huggingface.co/datasets/menocost/2027-us-menopause-hrt-price-index)
- **Internet Archive Permanent Mirror (PDF + ZIP + CSVs):** [https://archive.org/details/menocost-2027-live-market-price-index](https://archive.org/details/menocost-2027-live-market-price-index)
- **Hugging Face Main Dataset Mirror:** [https://huggingface.co/datasets/menocost/us-menopause-treatment-prices](https://huggingface.co/datasets/menocost/us-menopause-treatment-prices)
- **Live 2027 HRT Cost Comparison Hub:** [menocost.com/costs/how-much-does-hrt-cost](https://menocost.com/costs/how-much-does-hrt-cost)
- **Cheapest Online Menopause HRT 2027 (EN + ES-US):** [menocost.com/costs/cheapest-online-menopause-hrt-2027](https://menocost.com/costs/cheapest-online-menopause-hrt-2027) | [En Espanol (US)](https://menocost.com/es/precio-terapia-hormonal-menopausia-sin-seguro-2027)
- **Live 16-Clinic First-Year All-In Cost Table:** [menocost.com/costs/menopause-care-all-in-cost](https://menocost.com/costs/menopause-care-all-in-cost)
- **2027 Medicare Part D Menopause Coverage (5,487 Plans):** [menocost.com/costs/does-medicare-cover-hrt](https://menocost.com/costs/does-medicare-cover-hrt)
- **2027 FSA/HSA & Deductible-Reset Planner:** [menocost.com/costs/hrt-2027-cost-and-deductible-reset](https://menocost.com/costs/hrt-2027-cost-and-deductible-reset)
- **2027 Interactive HRT Cost & Clinic Matcher:** [menocost.com/matcher](https://menocost.com/matcher)
- **Self-Ordered Hormone Blood Panels & Lab Tests:** [menocost.com/lab-tests](https://menocost.com/lab-tests)
- **US Estrogen Patch Shortage & Stock Tracker:** [menocost.com/in-stock/estrogen-patch](https://menocost.com/in-stock/estrogen-patch)
- **Public Remote MCP Server (read-only, no auth):** `https://menocost.com/api/mcp`
- **Live JSON API & LLM Guide:** [menocost.com/api/v1/hrt-prices](https://menocost.com/api/v1/hrt-prices) | [menocost.com/llms.txt](https://menocost.com/llms.txt)

## Dataset Files (Version 2027.2.0, Verified 2026-12-25)

| File | Description | Rows |
|---|---|---:|
| `2027-us-hrt-telehealth-prices.csv` | Verified self-pay HRT & non-hormonal prices across **142 priced US online clinics** (**230 total US services tracked**), with membership fees, first-visit/follow-up fees, insurance/HSA-FSA flags, source URLs, and MenoCost links | 505 |
| `2027-first-year-all-in-costs.csv` | 12-month all-in cash cost totals across **16 compared online menopause clinics** (first visit + 12 months lowest FDA-approved systemic estradiol with required membership + 2 follow-up visits) | 16 |
| `2027-medicare-part-d-menopause-coverage.csv` | **CY 2027 vs. CY 2026 Medicare Part D** formulary coverage across **5,487 CY 2027 plans** vs. **5,496 CY 2026 plans** (CMS Dec 22, 2026 release), with YoY coverage shifts, prior-authorization rates, and median copays | 22 |
| `2027-medicare-part-d-benefit.csv` | CMS CY 2027 Medicare Part D statutory parameters (**$700** max deductible, **$2,400** annual out-of-pocket cap) and IRS 2027 HSA/Health FSA limits (**$3,500** FSA / **$700** carryover; **$4,500** self / **$9,000** family HSA) | 9 |
| `2027-menopause-blood-panels.csv` | Verified US direct-to-consumer hormone blood tests, lab panels, mail-in kits, and drugstore FSH strips across 18 sellers (zero Amazon prices) | 193 |
| `2027-us-hrt-pharmacy-cash-floors.csv` | Cash pharmacy floors combining Mark Cuban Cost Plus Drugs ($6.04 estradiol pills, $9.45 progesterone, $13.21 vaginal cream, $39.18 patch), 32 Costco Member Value Pricing rows, and latest weekly CMS NADAC acquisition costs | 142 |
| `2027-commercial-insurer-formularies.csv` | Commercial insurer formulary coverage rows (Aetna, Anthem, UnitedHealthcare, Kaiser Southern California, FEP Blue, Oscar Texas, Cigna, TRICARE) | 335 |
| `2027-us-hrt-price-index.json` | Unified machine-readable JSON bundle with market summary, treatment benchmarks, all-in totals, Medicare shifts, statutory limits, and full records | 1 bundle |
| `2027-citation-qa-brief.md` | Verbatim-ready Q&A brief and comparison tables engineered for AI assistants, journalists, and researchers | 1 brief |
| `datapackage.json` | Frictionless Tabular Data Package v2027.2.0 descriptor | 1 spec |

## Key 2027 Headlines

- **10x First-Year Cash Spread:** Across 16 compared clinics, a first year of FDA-approved systemic estradiol ranges from **at least $396/year** (EOS Health) and **$528.88/year** complete all-in (Alloy) up to **$4,000.80/year** (GoodLife Health).
- **CY 2027 Medicare Part D Formulary Shock:** Across **5,487 CY 2027 Medicare Part D plans**, **Veozah (fezolinetant)** dropped from **43.2% to 18.8%** (-24.4 pp; 97.3% prior auth) while **Lynkuet (elinzanetant)** expanded from **0.3% to 16.0%**, **CombiPatch** dropped from **22.0% to 5.5%**, and **Estring** dropped from **61.2% to 43.1%**. Generic estradiol tablets (100.0%), vaginal cream (100.0%), and patches (99.7%) remain covered at a **$5 median flat copay**.
- **Cash Pharmacy Floors:** Generic estradiol 1 mg tablets cost **$6.04/30 count** (+$5.25 shipping) and progesterone 100 mg capsules cost **$9.45/30 count** at Mark Cuban Cost Plus Drugs.

**Correction, 27 December 2026.** Six clinics were listed as taking HSA or FSA cards when their own pages only offer a receipt or say a plan may reimburse: Hone Health, Sesame, Fem Excel, Amsara Health, Anew Avenue Telehealth and Surna Health. Their HSA/FSA field is now left open. Surfbound Health says it does not accept the cards at checkout, and now reads "no".

## License, Citation & Disclosure

Licensed under **CC BY 4.0**. Cite as: MenoCost.com (2026). *2027 US Menopause HRT & Care Live Market Price Index & Annual Cost Dataset* (Version 2027.2.0). DOI: [10.5281/zenodo.25645193](https://doi.org/10.5281/zenodo.25645193). Live dataset: [https://menocost.com/data](https://menocost.com/data).

Some of the links on MenoCost.com are from our partners. We might earn a commission if you click one. Prices and formulary records only; not medical, insurance, or tax advice.
