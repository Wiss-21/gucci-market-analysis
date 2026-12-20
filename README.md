# Gucci across markets: price gaps and assortment

**Question.** For the same Gucci product, how much more or less does a customer see in Hong Kong, South Korea, the US, Canada, Australia and Sweden than in Germany, after exchange rates and sales tax, and which product types carry the biggest gaps?

**Second question.** Does Gucci run one assortment everywhere, or a different one per market: what each market carries, how its range is priced, and whether some product lines carry larger premiums?

**Decision it informs.** Where a luxury pricing team should look first when it wants to limit grey-market resale and shopping abroad, and whether price differences go with different ranges.

## Result

Median gap against the German price of the same item (matched on Gucci's product code, converted at the ECB rate on the snapshot date). *Pre-tax* removes the tax assumed to be inside the displayed price; *displayed* is what the website shows.

| Market | Matched items | Median gap, pre-tax | Median gap, displayed | Middle 80% of items (pre-tax) |
|---|---|---|---|---|
| Hong Kong | 3,403 | +44% | +21% | +29% to +58% |
| United States | 3,353 | +40% | +18% | +25% to +60% |
| Canada | 4,177 | +32% | +11% | +17% to +51% |
| South Korea | 2,988 | +29% | +19% | +16% to +39% |
| Australia | 2,379 | +20% | +11% | +13% to +29% |

- Every non-European market sits above Germany for the typical item, even before tax. Hong Kong is the largest gap and Australia the smallest. Order, pre-tax: Hong Kong > United States > Canada > South Korea > Australia. Neighbouring markets whose 95% bootstrap ranges overlap: none.
- Sweden: 100% of 4,831 matched items have exactly the same euro price as in Germany, so the pre-tax gap of -4.8% follows arithmetically from the different VAT rates. It is not an independent finding.
- By product type: ready-to-wear is highest and beauty and fragrance lowest, after subtracting each market's own overall median. The middle of the ranking is not reliable. By price level the pattern is mixed: the premium rises with price in United States and Canada; it is flat or falls elsewhere.
- Robustness: the exchange-rate source, the US exchange-rate date and outliers move the medians by at most 2.1 points (this does not test a real US price change between the two snapshot dates). On the 1,072 items sold in all six markets the medians move by at most 2.6 points and the order is unchanged. The result is **not** robust to the tax assumption: leaving taxes in changes the medians by 9 to 23 points.

### Assortment

United States sells 26% of its range (1,505 items) in no other market in the data; no other market is above 5%. These US-only items are not concentrated in one type (shoes are +6.7 points over-represented and ready-to-wear -6.2 points under-represented against the US range), and the US file is from an earlier date, so part of this may be timing. Hong Kong carries 54% of Germany's ready-to-wear but 80% of Germany's jewellery. Leaving kids' items out (South Korea has none), bags are 23% of the South Korea range against 17% of Germany's and 17% of Canada's. The median item costs 626 EUR before tax in Australia and 925 EUR in South Korea; this mixes the price level of each market with the composition of its range, and the two are not separated here. Among named lines with at least four markets, the gap relative to each market's own median runs from -11.0 points (Flora) to -0.3 points (GG Marmont), and items with no named line sit at +1.9. Most of that is product type (for example Flora items are mostly accessories, jewellery and beauty): within the same market and product type the lines run from -5.0 points (Flora) to +0.4 points (Ophidia). 70% of items have no named line, so this is a weak signal. Caution: some ranges are nearly empty for a whole product type (beauty and fragrance in Sweden; jewellery in Australia; kids in South Korea; watches in Australia). I checked that these are real zeros in the files and not a labelling artefact, but they may reflect what was scraped rather than a Gucci decision, so differences in what a market 'carries' should be read as differences in the files first.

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
