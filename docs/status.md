# Toolshop case study status

The cart suite covers CART-01 through CART-15. The owner personally ran the three-step cart baseline and later reran the first two Playwright cases in headed Chrome. The assistant implemented and executed the expanded automated suite. See the [execution report](test-results.md) for the local release assessment.

## GitHub Actions

| Run | Observed result |
| --- | --- |
| [Public demo target](https://github.com/Shagato/toolshop-cart-qa/actions/runs/50088370591) | Toolshop returned HTTP 403 to the runner. Both tests stopped during setup. The downloaded JUnit report counted two failures. |
| [First pinned Toolshop run](https://github.com/Shagato/toolshop-cart-qa/actions/runs/50089755401) | Database seeding succeeded. The UI readiness request hit a connection reset while Angular was starting. |
| [Pinned run with readiness polling](https://github.com/Shagato/toolshop-cart-qa/actions/runs/50091022223) | The local stack started and seeded. Both tests timed out before their cart assertions while waiting for Add to Cart. GitHub reported the results artifact upload as successful. |

The current local revision resolves product IDs through the selected environment's catalog API. This handles regenerated seed IDs. The updated workflow uses the same lookup against its pinned instance. The latest 15-case follow-up was verified locally. No hosted result is recorded for that revision.
