# Cart execution report

The assistant executed the 12-case suite on 2026-12-17 against the hosted Toolshop demo. The storefront reported v2.5, built 2026-12-14. The environment was Linux, Google Chrome in headless mode, Python 3.14.4 and pytest-playwright 0.10.0.

```bash
.venv/bin/python -B -m pytest tests/test_cart.py -v --browser-channel chrome --tracing=retain-on-failure --junitxml=test-results/full-cart.xml
```

The full run produced **10 passed and 2 failed**. One failure came from the test expecting different empty-cart copy. After correcting that assertion, the isolated CART-09 retest passed. The combined case verdict is **11 passed and 1 failed** across those two runs. Pytest reported a dependency deprecation warning.

| Case | Verdict | Observed result |
| --- | --- | --- |
| CART-01 | Pass | One pliers row, quantity 1 and $9.17 total. |
| CART-02 | Pass | Both products at quantity 1 and $20.31 total. |
| CART-03 | Pass | Adding the pliers again produced one line at quantity 2 and $18.34 total. |
| CART-04 | Pass | Pliers reached 2 and $18.34 on the line. Hammer stayed at 1 and cart total became $29.48. |
| CART-05 | Pass | Decreasing the pliers returned the cart to two single units and $20.31. |
| CART-06 | Fail | The field still showed 1.5 after the API rejected the update. See [CART-BUG-01](defects/CART-BUG-01.md). |
| CART-07 | Pass | The field did not retain −1 and the cart total stayed at $9.17. |
| CART-08 | Pass | The hammer disappeared. Two pliers remained and the total was $18.34. |
| CART-09 | Pass on retest | Removing the last product showed “The cart is empty. Nothing to display.” and removed the cart total. |
| CART-10 | Pass | Refresh preserved both items at quantity 1 and $20.31 total. |
| CART-11 | Pass | The decimal line amounts were $9.17 and $11.14. The total was $20.31. |
| CART-12 | Pass | Adding three pliers from the product page produced quantity 3 and $27.51 total. |

Require CART-06 to pass after correcting the UI behavior before declaring the scoped quantity validation ready. Review the [CI status](status.md) separately.

## Targeted CART-06 retest

Codex reran CART-06 locally in headless Google Chrome on Linux on 2026-12-18. The targeted run reported one failure and eleven deselections. It reproduced HTTP 422 and the quantity field retaining `1.5`. See the sanitized [defect evidence](defects/CART-BUG-01.md).

## Saved-state follow-up

Codex ran all 15 cases in headless Google Chrome on Linux on 2026-12-18 using Python 3.14.4 and pytest-playwright 0.10.0. The first run reported **11 passed and 4 failed**. CART-06 reproduced the display defect. Traces showed three setup failures before the intended assertions. CART-11 received HTTP 500 on the cart read. CART-12 received HTTP 422 with “The selected product id is invalid.” CART-13 received HTTP 404 on the product API read. The underlying cause of those setup errors was not established.

A targeted rerun of CART-11, CART-12, and CART-13 in fresh browser contexts passed all three. The **combined verdict was 14 passed and 1 failed across the full run and targeted rerun**. Pytest reported the existing dependency deprecation warning.

| New case | Observed result |
| --- | --- |
| CART-13 | After the update returned HTTP 422, a GET of the same cart still showed one Slip Joint Pliers. Passed on targeted rerun. |
| CART-14 | Refresh restored quantity 1 and the $9.17 cart total. Passed in the full run. |
| CART-15 | Entering 2 after the rejected edit succeeded without refreshing. The UI showed quantity 2 and $18.34, and the cart API returned quantity 2. Passed in the full run. |

The original UI defect remains open. These checks establish saved cart behavior for the tested session. Order submission stays outside the study. [Defect report](defects/CART-BUG-01.md)

Reproduce from the repo root in an installed environment:

```bash
python -m pytest tests/test_cart.py -v --browser-channel chrome
python -m pytest tests/test_cart.py -v --browser-channel chrome -k 'cart_11 or cart_12 or cart_13'
```
