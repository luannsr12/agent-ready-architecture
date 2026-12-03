# Cart agent instructions

Read `contract.md` and `scope.json`. Own only cart calculations and rendering. Preserve the three public exports; do not import delivery or application state. Use integer cents and immutable updates. Keep the view factory dependency-injected, test IDs stable and accessibility semantics intact. Do not change the UI contract to accommodate a proposed implementation. If the request needs a contract change, escalate rather than editing the contract. Run all tests, including integration. Report the diff and any unmet requirement.
