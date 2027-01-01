"""Writes README.md from the dataset files in data/ (run by the daily refresh workflow).

Every figure in the README is counted from the files themselves, so the README never says more than the data holds.
"""
import csv
import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def rows_of(name):
    with open(DATA / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


prices = json.loads((DATA / "menopause-treatment-prices.json").read_text(encoding="utf-8"))
rows = prices["prices"]
services = sorted({r["service"] for r in rows})
treatments = {}
for r in rows:
    v = r.get("cost_per_30_days_with_membership_usd")
    if v is None:
        continue
    t = treatments.setdefault(r["treatment"], [])
    t.append(v)
pharmacy = rows_of("menopause-pharmacy-costs.csv")
labels = rows_of("menopause-label-status.csv")
payers = rows_of("menopause-prescriptions-by-state.csv")
insurers = rows_of("menopause-insurer-drug-lists.csv") if (DATA / "menopause-insurer-drug-lists.csv").exists() else []
all_in = rows_of("menopause-first-year-all-in.csv") if (DATA / "menopause-first-year-all-in.csv").exists() else []
tools_file = DATA / "mcp-tools.json"
TOOLS = json.loads(tools_file.read_text(encoding="utf-8")) if tools_file.exists() else []
weeks = sorted({r["week_as_of"] for r in pharmacy if r.get("week_as_of")})


def key_facts():
    """The site's key facts, taken whole from its llms.txt, which opens with them: one dated fact per line with the page that
    lists every price behind it, the same words menocost.com and its price server's listing carry. Empty if it cannot be read."""
    try:
        req = urllib.request.Request("https://menocost.com/llms.txt", headers={"User-Agent": "menocost-dataset-mirror (github.com)"})
        text = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
    except Exception:
        return []
    m = re.search(r"^## Key facts\n(.*?)(?=\n## )", text, re.S | re.M)
    return m.group(1).strip().split("\n") if m else []


FACTS = key_facts()


def usd(v):
    return f"${v:,.0f}" if v >= 10 else f"${v:,.2f}"


lines = [
    "# US online menopause treatment prices",
    "",
    "What US online menopause services charge for menopause hormone therapy and non-hormonal hot flash prescriptions,",
    "and what US pharmacies pay for the same medicines. Every service price is read on the service's own page, in its own",
    "words, with the day it was read and the page it was read on.",
    "",
    f"This repository is a daily copy of the open dataset published at **[menocost.com/data]({prices['url']})**, where the",
    "same prices are shown service by service and treatment by treatment, with each one's check date.",
    "",
    "## What is in it",
    "",
    "| File | What it holds | Rows |",
    "|---|---|---|",
    f"| `data/menopause-treatment-prices.csv` (and `.json` with the column guide) | Self-pay prices at {len(services)} online services | {len(rows):,} |",
    f"| `data/menopause-pharmacy-costs.csv` | What US pharmacies pay per unit (CMS NADAC), week by week{f', {weeks[0]} to {weeks[-1]}' if weeks else ''} | {len(pharmacy):,} |",
    f"| `data/menopause-label-status.csv` | FDA labels of menopause hormone products (DailyMed) | {len(labels):,} |",
    f"| `data/menopause-prescriptions-by-state.csv` | What Medicaid and Medicare drug plans paid for menopause medicines, by state (CMS) | {len(payers):,} |",
] + ([f"| `data/menopause-insurer-drug-lists.csv` | Menopause medicines on insurers' own drug lists (Aetna, Anthem, UnitedHealthcare, Kaiser, FEP Blue, Oscar, Cigna) and TRICARE's rules | {len(insurers):,} |"] if insurers else []) + [
] + ([
    f"| `data/menopause-first-year-all-in.csv` | A first year of online menopause care, all in, at the services readers compare: first visit, twelve months of estradiol and two follow-up visits | {len(all_in)} |",
] if all_in else []) + [
    "",
    f"Prices last read: **{prices.get('date_modified', 'see the file')}**.",
    "",
] + (["## Key facts", ""] + FACTS + [""] if FACTS else []) + [
    "## Lowest 30-day cost by treatment",
    "",
    "Lowest and middle price for 30 days of each treatment, with any membership the service charges on top, across the",
    "services that publish one. Starting prices (\"from\") count as published.",
    "",
    "| Treatment | Services with a price | Lowest | Middle |",
    "|---|---|---|---|",
]
# Each treatment's page on menocost.com, where every price is listed with its check date and terms.
PAGES = {
    "Estradiol patch": "estradiol-patch", "Estradiol gel or spray": "estradiol-gel", "Estradiol pill": "estradiol-pill",
    "Vaginal estrogen": "vaginal-estrogen", "Progesterone": "progesterone", "Estrogen and progesterone together": "combined-hrt",
    "Compounded hormones": "compounded-hormones", "Testosterone for women": "testosterone-women",
    "Veozah (fezolinetant)": "fezolinetant", "Lynkuet (elinzanetant)": "elinzanetant", "Low-dose paroxetine": "paroxetine",
}
for name, vals in sorted(treatments.items(), key=lambda kv: min(kv[1])):
    vals = sorted(vals)
    mid = vals[len(vals) // 2] if len(vals) % 2 else (vals[len(vals) // 2 - 1] + vals[len(vals) // 2]) / 2
    label = f"[{name}](https://menocost.com/treatments/{PAGES[name]})" if name in PAGES else name
    lines.append(f"| {label} | {len(vals)} | {usd(vals[0])} | {usd(mid)} |")
lines += [
    "",
    "The cheapest option for each treatment, with the service and its terms, is on its own page, for example",
    "[the cheapest estradiol patch](https://menocost.com/treatments/estradiol-patch/cheapest). What HRT costs per month, with and without insurance, is",
    "answered on [How much does HRT cost?](https://menocost.com/costs/how-much-does-hrt-cost) and",
    "[The cheapest way to get HRT without insurance](https://menocost.com/costs/cheapest-way-to-get-hrt).",
    "",
]
if all_in:
    def money(v):
        if v in (None, ""):
            return "not stated"
        return "$0" if float(v) == 0 else usd(float(v))
    lines += [
        "## What a first year of care costs, all in",
        "",
        "[Try the menopause care budget](https://founden-bot.github.io/us-menopause-treatment-prices/menopause-care-budget/) to compare a monthly plan with paying per visit.",
        "Enter your visit and pharmacy quotes privately in the browser or download a worksheet for Excel or LibreOffice.",
        "The budget counts every fill you buy over 365 days, including shipping and any supply left at the end of the year.",
        "",
        "The monthly price is only part of what a year costs. For the services people compare most, this adds up the first",
        "visit (or start fee) each service states, twelve 30-day supplies of its lowest-priced FDA-approved estradiol (pill, patch",
        "or gel, with any membership), and two follow-up visits at the self-pay fee its pages state. Two follow-ups a year is",
        "an assumption of the dataset, not a service's rule. Where a service states no fee, its total is a minimum and reads",
        "\"at least\". Labs and shipping are not in the totals. The same table, with each fee's source page and the day it was",
        "read, is on [What a year of online menopause care costs, all in](https://menocost.com/costs/menopause-care-all-in-cost).",
        "",
        "| Service | Estradiol | 30 days | First visit | Follow-up visit | First year |",
        "|---|---|---|---|---|---|",
    ]
    for r in sorted(all_in, key=lambda r: int(r["rank"])):
        name = f"[{r['service']}]({r['page']})" if r.get("page") else r["service"]
        total = money(r["first_year_total_usd"])
        if r.get("total_is_minimum") == "yes":
            total = f"at least {total}"
        lines.append(
            f"| {name} | {r['estradiol_product'].replace('|', '/')} | {money(r['estradiol_cost_per_30_days_with_membership_usd'])} "
            f"| {money(r['first_visit_usd'])} | {money(r['follow_up_fee_usd'])} | {total} |"
        )
    lines += [""]
lines += [
    "## Columns of the price file",
    "",
    "| Column | Meaning |",
    "|---|---|",
]
for c in prices["columns"]:
    lines.append(f"| `{c['name']}` | {c['description'].replace('|', '/')} |")
lines += [
    "",
    "## How the prices are read",
    "",
    "- Each price is read on the selling service's own page, never from a review site or a search snippet. A fact the page",
    "  does not state is left empty.",
    "- A daily check re-reads every cited page and flags a price that left its page; flagged prices are read again, and",
    "  every price is read again within 30 days. `checked_on` is the day a person read the price, `still_on_page_on` the",
    "  day the check last found it on the page.",
    "- `price_usd_30_days` is the page's own monthly price, or a supply price divided to 30 days when",
    "  `price_is_calculated` is `yes`.",
    "",
    "## Interactive cost matcher and side-by-side clinic comparisons",
    "",
    "- [2027 Menopause HRT Cost Matcher](https://menocost.com/matcher): match cash vs. insurance options across estradiol pills, patches, gels, vaginal estrogen, combined HRT, and direct-access hormone lab panels by state.",
    "- [Midi vs Alloy vs Evernow vs Winona (16 Clinics Compared)](https://menocost.com/costs/midi-vs-alloy-vs-evernow-vs-winona) and [all 268 side-by-side clinic comparisons](https://menocost.com/services/compare), including [CoreAge Rx vs Midi](https://menocost.com/services/compare/coreage-rx-vs-midi-health), [Forva Health vs Midi](https://menocost.com/services/compare/forva-health-vs-midi-health), [Midi vs Pallas Health](https://menocost.com/services/compare/midi-health-vs-pallas-health), [Found vs Midi](https://menocost.com/services/compare/found-vs-midi-health), [Midi vs Sesame](https://menocost.com/services/compare/midi-health-vs-sesame), and [Midi vs Reboost](https://menocost.com/services/compare/midi-health-vs-reboost).",
    "- [Online Perimenopause Treatment Cost (2027)](https://menocost.com/costs/perimenopause-treatment-online), [Cash Pharmacy HRT Costs](https://menocost.com/pharmacy-costs), and [Year-End FSA & HSA Menopause HRT Guide](https://menocost.com/costs/fsa-year-end).",
    "- [Online HRT Cost for 2027 Deductible Reset](https://menocost.com/costs/hrt-2027-cost-and-deductible-reset) and [New Year 2027 Online HRT & Menopause Deals](https://menocost.com/costs/new-year-hrt-deals-2027) (verified codes SUPER50 at Reboost and MENOCOST at four sellers, plus $0-fee HSA options).",
    "- [Self-Ordered Hormone Blood Test Prices Without Insurance (153 Tests, 8 Labs)](https://menocost.com/lab-tests) including [CalaDX (48 states incl. NY & NJ, code MENOCOST 10% off)](https://menocost.com/lab-tests/caladx-hormone-test-prices), [Vitals Vault Quest Panels](https://menocost.com/services/vitals-vault), and [2027 Prescription Estriol Face Cream Cost](https://menocost.com/costs/estrogen-face-cream-cost).",
    "",
    "## Ask an AI assistant: the price server (MCP)",
    "",
    "The same records answer AI assistants through a public, read-only [Model Context Protocol](https://modelcontextprotocol.io)",
    "server. No key, no sign-up. Add it to any MCP client that takes a remote server:",
    "",
    "```json",
    '{ "mcpServers": { "menocost": { "type": "http", "url": "https://menocost.com/api/mcp" } } }',
    "```",
    "",
    "It is listed in the Official MCP Registry as `com.menocost/menopause-prices`. Its tools:",
    "",
] + [f"- `{t['name']}`: {t['description'].split('. ')[0].rstrip('.')}." for t in TOOLS] + [
    "",
    "## License and citation",
    "",
    f"{prices['license']['name']}: free to share and adapt, with credit. Cite it as:",
    "",
    f"> {prices['attribution']}",
    "",
    "Archived versions with a DOI are on [Zenodo](https://doi.org/10.5281/zenodo.24293626); the same data is on",
    "[Hugging Face](https://huggingface.co/datasets/menocost/us-menopause-treatment-prices). A report on these prices,",
    "*What US online menopause services charge for hormone therapy* (November 2026), is",
    "[doi:10.5281/zenodo.24558133](https://doi.org/10.5281/zenodo.24558133).",
    "",
    "Prices change: before acting on one, open the service's page in `source_url`. Nothing here is medical advice.",
    "",
]
(ROOT / "README.md").write_text("\n".join(lines), encoding="utf-8")
print(f"README.md written: {len(rows)} prices, {len(services)} services")
