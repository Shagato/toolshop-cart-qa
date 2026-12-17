# Toolshop cart QA case study

Independent practice on [Toolshop](https://practicesoftwaretesting.com/), a [source-available application built for testing practice](https://github.com/testsmith-io/practice-software-testing).

The study checks whether the cart keeps product identity, quantity, and subtotal consistent as a shopper adds, updates, and removes items. The workflow ends at the cart.

## Evidence

- [Cart test design](docs/test-cases.md) lists 12 draft cases and identifies candidates for browser automation.
- The owner reported three passing baseline steps. The displayed subtotal matched the prediction after adding two products ($20.31), increasing the first quantity ($29.48), and removing the second product ($18.34). The remaining draft cases await execution.

- On 2026-12-17, the owner reran both [Playwright tests](tests/test_cart.py) in headed Google Chrome on Linux with Python 3.14.4 and pytest-playwright 0.10.0. CART-04 and CART-08 both passed. Pytest reported a deprecation warning about the dependency’s `base_url` fixture.

For a repeatable run, start with an empty cart and select two available products with different displayed unit prices. Record the browser, date, site version if shown, and the product names and prices. Calculate the expected subtotal before each action.
## Run the automated checks

Install the versions in [requirements.txt](requirements.txt) in a virtual environment. Then run:

```bash
python -m playwright install chromium
python -m pytest tests/test_cart.py -v --browser chromium
```

Local runs default to the hosted practice site. Private CI starts a fresh Toolshop Sprint 5 stack pinned to revision `c78f7ed6bb0bd30ad1b3cbd91c5193210f404d1b`. It seeds the stock catalog and resolves the two product IDs by name and expected price before running the same browser assertions. Toolshop upstream source is checked out only on the runner. [Upstream license](https://github.com/testsmith-io/practice-software-testing/blob/c78f7ed6bb0bd30ad1b3cbd91c5193210f404d1b/LICENSE)

## Verify the first GitHub Actions run

After the approved push to the private repository, open **Actions → Toolshop cart tests**. Check that the run points to the pushed commit and that **Run cart tests** reports both CART-04 and CART-08 as passed. Download **toolshop-cart-results** and confirm the JUnit report shows two tests with zero failures, errors, or skips. If a browser check fails, use the retained Playwright trace to inspect the failing step. Record the run link and commit before requesting publication approval.
