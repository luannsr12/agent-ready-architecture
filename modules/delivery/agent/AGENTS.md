# Delivery agent instructions

Read `contract.md` and `scope.json`. Own only delivery quote and rendering. Accept subtotal in integer cents through the public interface; do not inspect or import the cart. Keep `quote` and `createDeliveryView` stable. Preserve fee boundary, accessibility semantics and view IDs. Do not change contracts or tests. Escalate business rule changes to the maintainer. Run all tests and report actual results.
