# Cart test design

The scope covers the hosted Toolshop cart from adding products through removing them. Use Slip Joint Pliers (A, $9.17) and Thor Hammer (B, $11.14). Start with a fresh browser context for each case. Compare the cart total before shipping or payment. The whole-unit and same-session persistence rules are case-study expectations.

| ID | Setup and action | Expected cart behavior | Risk |
| --- | --- | --- | --- |
| CART-01 | Add one A to an empty cart. | A appears once, at quantity 1. Subtotal is a. | Wrong product or price |
| CART-02 | Start with A, then add one B. | Both products remain identifiable at quantity 1. Subtotal is a + b. | New item replaces prior selection |
| CART-03 | Start with one A, then add A again through the catalog. | The cart represents two units of A and subtotal is 2a. Confirm the display convention before requiring a single line. | Repeat add loses or duplicates units |
| CART-04 | Start with one A and one B. Increase A to 2. | A shows 2, B stays at 1 and subtotal is 2a + b. | Quantity update leaves stale subtotal |
| CART-05 | Start with A at 2 and B at 1. Reduce A to 1. | Only A changes and subtotal returns to a + b. | Decrease applies to the wrong item or price |
| CART-06 | If quantity accepts typing, attempt a fractional quantity for A. | The cart does not retain a fractional count for a whole-unit product. Confirm the supported feedback. | Invalid unit count affects price |
| CART-07 | If quantity accepts typing, attempt a negative quantity for A. | The cart does not retain a negative quantity or subtract from the subtotal. Confirm the supported feedback. | Negative total or invalid cart state |
| CART-08 | Start with A at 2 and B at 1. Remove B using the cart control. | A stays at 2 and subtotal becomes 2a. | Removal modifies the remaining line |
| CART-09 | Remove the only line from the cart. | The cart shows an empty state with no lingering item amount. | Removed item remains in the total |
| CART-10 | Put A and B in the cart, refresh in the same session. | Confirm the intended persistence rule. Under a same-session persistence rule, the same lines, quantities and subtotal return. | Cart state lost or duplicated after refresh |
| CART-11 | Choose two products with non-whole unit prices and add one of each. | The displayed subtotal equals the exact sum of the displayed unit prices at the currency precision. | Rounding or formatting discrepancy |
| CART-12 | Add A with quantity 3 through the product page if supported. | Cart contains three units of A and subtotal is 3a. | Product-page quantity ignored on add |
| CART-13 | Add one A. Enter 1.5 and read the same cart from its API after the update response. | Update returns HTTP 422 with a quantity validation error. The saved cart still has only A at quantity 1. | Rejected edit persists in cart state |
| CART-14 | Add one A. Enter 1.5, wait for rejection, then refresh. | The page shows the last accepted quantity of 1 and a $9.17 cart total. | Reload restores an invalid pending value |
| CART-15 | Add one A. Enter 1.5, wait for rejection, then enter 2 without refreshing. | The update succeeds. The UI and saved cart agree on quantity 2 and the UI total is $18.34. | A rejected edit prevents recovery with valid input |

All 15 case IDs map to [Playwright tests](../tests/test_cart.py). See the [execution report](test-results.md) for actual outcomes and the [project status](status.md) for the CI limitation.
