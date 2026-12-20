"""Generate README.md from outputs/results.json (run after the notebook)."""
import json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
r = json.load(open("outputs/results.json"))
N = lambda m: m.replace(".", " ")
gap = [x for x in r["gap"]]
rows = "\n".join(f"| {N(x['market'])} | {x['matched_items']:,} | {x['median_gap_pretax']:+.0%} | {x['median_gap_displayed']:+.0%} | {x['p10_pretax']:+.0%} to {x['p90_pretax']:+.0%} |"
                 for x in gap if x["market"] != "Sweden")
ns = [abs(v) * 100 for v in r["no_tax_shift"].values()]
_unused = {g: [v for m, v in row.items() if m != "Sweden" and v is not None] for g, row in r["group_medians"].items()}
rel = sorted((v, g) for g, v in r["type_rel"].items())
low = rel[0][1].lower(); high = rel[-1][1].lower()
se = next(x for x in gap if x["market"] == "Sweden")
md = f"""# Gucci across markets: price gaps and assortment

**Question.** For the same Gucci product, how much more or less does a customer see in Hong Kong, South Korea, the US, Canada, Australia and Sweden than in Germany, after exchange rates and sales tax, and which product types carry the biggest gaps?

**Second question.** Does Gucci run one assortment everywhere, or a different one per market: what each market carries, how its range is priced, and whether some product lines carry larger premiums?

**Decision it informs.** Where a luxury pricing team should look first when it wants to limit grey-market resale and shopping abroad, and whether price differences go with different ranges.

## Result

Median gap against the German price of the same item (matched on Gucci's product code, converted at the ECB rate on the snapshot date). *Pre-tax* removes the tax assumed to be inside the displayed price; *displayed* is what the website shows.

| Market | Matched items | Median gap, pre-tax | Median gap, displayed | Middle 80% of items (pre-tax) |
|---|---|---|---|---|
{rows}

- Every non-European market sits above Germany for the typical item, even before tax. {N(gap[0]['market'])} is the largest gap and {N([x for x in gap if x['market'] != 'Sweden'][-1]['market'])} the smallest. Order, pre-tax: {r['rank_pretax']}. Neighbouring markets whose 95% bootstrap ranges overlap: {'; '.join(r['overlap_pretax']) or 'none'}.
- Sweden: {r['sweden_same_price_share']:.0%} of {r['sweden_n']:,} matched items have exactly the same euro price as in Germany, so the pre-tax gap of {se['median_gap_pretax']:+.1%} follows arithmetically from the different VAT rates. It is not an independent finding.
- By product type: {high} is highest and {low} lowest, after subtracting each market's own overall median. The middle of the ranking is not reliable. By price level the pattern is {r['band_verdict']}.
- Robustness: the exchange-rate source, the US exchange-rate date and outliers move the medians by at most {r['max_shift_ab_d'] * 100:.1f} points (this does not test a real US price change between the two snapshot dates). On the {r['basket_n']:,} items sold in all six markets the medians move by at most {r['basket_max_shift'] * 100:.1f} points and the order {'is unchanged' if r['basket_same_order'] else 'changes'}. The result is **not** robust to the tax assumption: leaving taxes in changes the medians by {min(ns):.0f} to {max(ns):.0f} points.

### Assortment

{r['as_text']}

The assortment findings are weaker than the price findings: price gaps use items present in both files, while assortment depends on how completely each website was captured.

![gap by market](outputs/price_gap_by_market.png)
![gap by type](outputs/price_gap_by_type.png)
![price tiers](outputs/price_tiers_by_market.png)

## Limits

The notebook ends with a full list. The ones that matter most: these are **list prices from autumn 2023** with no sales, so the numbers describe a past snapshot; **tax treatment per website is an assumption**, not in the data; only items sold in both countries are compared; the same product code might hide regional variants; and import duties, margins and tourist VAT refunds are not modelled. The data licence is listed as unknown, so the raw files are not in this repository.

## Reproduce

```
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python src/download_gucci.py          # fetches the 7 price files into data/raw/
cd notebooks && jupyter nbconvert --to notebook --execute --inplace gucci_price_gaps.ipynb
python ../src/build_readme.py         # regenerates this README from outputs/results.json
```

Tools: DuckDB (SQL), pandas, matplotlib, ECB reference rates from the Frankfurter API (saved in `outputs/ecb_rates.json` so the notebook runs offline). Data: DBQ / Data Boutique Gucci price lists on Hugging Face.
"""
open("README.md", "w").write(md)
print("ok")
