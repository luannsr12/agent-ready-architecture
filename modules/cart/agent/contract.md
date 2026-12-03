# Cart contract · v1

Responsibility: display a cart, calculate its subtotal and request quantity changes. No delivery pricing, network, persistence or global state.

## API and invariants

| ID | Required behavior |
|---|---|
| C01 | `subtotal(lines)` returns exact integer cents; empty array returns 0. |
| C02 | Each item has unique nonempty string `id`, nonempty `name`, integer `priceCents` from 0 to 100,000,000 and integer `quantity` from 1 to 10. Invalid values are rejected; overflow is rejected. |
| C03 | `changeQuantity(lines,id,delta)` returns a new array and does not mutate the input. Other item values remain unchanged. |
| C04 | Only ±1 deltas are accepted; quantity saturates at 1 and 10; unknown IDs are rejected. |
| C05 | `createCartView(h, primitives)` returns a view factory consuming `{lines,onChange}`. Card: white, 16 dp padding/radius, full width, 1 dp #E2E8F0 border; heading 18 sp, weight 700, header role; subtotal uses `R$ 0,00` formatting. |
| C06 | Quantity controls: 44 × 44 dp, button role, meaningful labels, disabled at boundaries; callback receives `(id, ±1)`. Stable test IDs: `cart-card`, `cart-title`, `cart-total`, `plus-ID`, `minus-ID`, `quantity-ID`. |

Tests: `../tests/contract.test.cjs`. The maintainer owns this contract and its tests. C02 overflow behavior exists in implementation; the current tests sample invalid inputs, not all possible arrays.
