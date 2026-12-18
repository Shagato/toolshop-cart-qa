# Toolshop cart QA case study

Independent practice on [Toolshop](https://practicesoftwaretesting.com/), a [source-available application built for testing practice](https://github.com/testsmith-io/practice-software-testing).

The study checks whether the cart keeps product identity, quantity, and subtotal consistent as a shopper adds, updates, and removes items. The workflow ends at the cart.

## Start with the open defect

A targeted retest reproduced CART-06. The quantity field still displayed `1.5` after Toolshop returned HTTP 422 and said the quantity must be an integer. A separate cart read confirmed the saved quantity stayed at 1. Refresh restored the display, and a valid update to 2 succeeded without a refresh. [CART-BUG-01](docs/defects/CART-BUG-01.md)

## Evidence

- [Cart test design](docs/test-cases.md) maps 15 scenarios to Playwright checks.
- The owner reported three passing baseline steps. The displayed subtotal matched the prediction after adding two products ($20.31), increasing the first quantity ($29.48), and removing the second product ($18.34).
- On 2026-12-17, the owner reran both [Playwright tests](tests/test_cart.py) in headed Google Chrome on Linux with Python 3.14.4 and pytest-playwright 0.10.0. CART-04 and CART-08 both passed. Pytest reported a deprecation warning about the dependency’s `base_url` fixture.
- The [execution report](docs/test-results.md) records the expanded run and targeted retest. The combined verdict was 14 passes and one open defect. The [project status](docs/status.md) records the hosted CI limitation.

For a repeatable run, start with an empty cart and select two available products with different displayed unit prices. Record the browser, date, site version if shown, and the product names and prices. Calculate the expected subtotal before each action.

## Run the automated checks

Install the versions in [requirements.txt](requirements.txt) in a virtual environment. Then run:

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest tests/test_cart.py -v --browser chromium
```

Local runs default to the hosted practice site. Private CI starts a fresh Toolshop Sprint 5 stack pinned to revision `c78f7ed6bb0bd30ad1b3cbd91c5193210f404d1b`. It seeds the stock catalog. Both environments resolve product IDs by exact name at runtime, then verify the expected cart amounts in the browser. Toolshop upstream source is checked out only on the runner. [Upstream license](https://github.com/testsmith-io/practice-software-testing/blob/c78f7ed6bb0bd30ad1b3cbd91c5193210f404d1b/LICENSE)

## Verify GitHub Actions

Open **Actions → Toolshop cart tests** and confirm that the run points to the intended commit. A complete run of the expanded suite reports 15 cases. Download **toolshop-cart-results** and compare the JUnit counts with the logs. If any checks fail, review the retained traces and identify whether the tests reached their cart assertions. See the [project status](docs/status.md) for the latest hosted result.
