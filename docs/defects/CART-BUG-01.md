# CART-BUG-01 · Cart displays a rejected fractional quantity

**Status:** Open and reproduced on the hosted practice site. **Suggested severity:** Medium, because cart display and accepted state can disagree.

1. Open Toolshop in a fresh Chrome session and add one Slip Joint Pliers.
2. Open the cart, enter `1.5` in the pliers quantity field, and press Tab.
3. Observe the field and the quantity update in the browser trace.

**Expected.** The UI rejects the fractional quantity and restores or clearly distinguishes the last accepted whole-unit count.

**Observed.** The quantity update returned HTTP 422. The field retained `1.5` throughout the five-second assertion window. The test failed before checking the post-update total. Persistence and order impact remain unverified.

## Local retest evidence

Codex reran CART-06 on 2026-12-18 in headless Google Chrome on Linux. It failed at the quantity assertion.

| Evidence | Captured observation |
| --- | --- |
| Quantity update response | HTTP 422. “The quantity field must be an integer.” |
| Cart quantity field after the error | “Quantity for Slip Joint Pliers” displayed `1.5` through the five-second assertion window. |

The excerpt omits request identifiers and other trace data. The original run and retest are recorded in the [execution report](../test-results.md).
