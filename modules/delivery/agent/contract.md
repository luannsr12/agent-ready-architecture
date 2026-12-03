# Delivery contract · v1

Responsibility: calculate a quote and present delivery choices. Receives cart subtotal as a value, not as a dependency on cart.

| ID | Required behavior |
|---|---|
| D01 | `quote(subtotalCents, 'standard')` returns `{feeCents,totalCents}`. Fee is 790 cents below 8000 cents, zero at or above 8000 cents. |
| D02 | Express delivery costs 1490 cents regardless of subtotal. Total is subtotal plus fee. |
| D03 | Reject negative, fractional, nonnumeric or unsafe subtotals, unknown modes and overflow. |
| D04 | `createDeliveryView(h, primitives)` consumes `{subtotalCents,mode,onSelect}`. Card: white, padding/radius 16 dp, width 100%, border 1 dp #E2E8F0; heading 18 sp, weight 700, header role; total formatted in BRL. |
| D05 | Delivery options have minimum height 56 dp, radius 12 dp, radio role and checked state. Selected border #0D6865; unselected #E2E8F0. Callback receives mode; zero fee shown as `Grátis`. IDs: `delivery-card`, `delivery-title`, `delivery-standard`, `delivery-express`, `delivery-total`. |

Tests: `../tests/contract.test.cjs`. This is a fictitious business policy, not a representation of any real company's rules.
