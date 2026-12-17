# CART-BUG-01 · Cart displays a rejected fractional quantity

**Status:** Open observation from the hosted practice site. **Suggested severity:** Medium, because cart display and accepted state can disagree.

1. Open Toolshop in a fresh Chrome session and add one Slip Joint Pliers.
2. Open the cart, enter `1.5` in the pliers quantity field, and press Tab.
3. Observe the field and the quantity update in the browser trace.

**Expected.** The UI rejects the fractional quantity and restores or clearly distinguishes the last accepted whole-unit count.

**Observed.** The quantity update returned HTTP 422. The field retained `1.5` throughout the five-second assertion window. The test failed before checking the post-update total. Persistence and order impact remain unverified.

Evidence comes from CART-06 in the [local run](../test-results.md). Its retained Playwright trace is under the local ignored test-results directory. No upstream issue has been filed.
