# Architecture decisions

## ADR-001 — module boundaries

The application shell composes two independent modules. Cart exports a subtotal in integer cents; Delivery receives only that value. Each module owns its domain and view, has a public interface, a human-readable contract, model-neutral instructions and independently maintained tests. A small adapter allows the real React Native element factory to be exercised without a native simulator. The shell owns state and orchestration.

## ADR-002 — authority is separate from implementation

A maintainer grants one module and exact file per task. Agent instructions help comprehension, but the grant is enforced at the Git object boundary by `scripts/gate.py`. It reads the scope manifest from the trusted baseline, not the candidate. The candidate must descend from the baseline; renames, deletions, file mode changes and edits outside the allowlist are rejected. A fresh staging directory is reconstructed from the baseline and only authorized candidate files are copied into it. Tests and their harness therefore come from the baseline. No candidate package scripts are run.

## ADR-003 — protected tests are executable requirements

Tests verify domain rules, boundary conditions, immutability, actual component-factory output (style props, semantic roles, labels, callbacks) and cross-module integration. The maintainer can revise tests and contracts through a distinct human-reviewed change, not within an implementation grant. A second agent may propose tests but cannot authorize them. An agent cannot silently broaden a grant or make a failing test disappear by editing it in a candidate commit.

## ADR-004 — reusable context, independent of model

An onboarding agent first reads the code and drafts its understanding; the maintainer compares it to intended requirements and corrects it. The resulting approved documentation becomes the shared operating context. Future sessions read the root and local instructions. This is context preparation, not fine-tuning; a new provider can use the same artifacts.

## ADR-005 — deliberately limited demo

One implementation file per module makes exact scope visible. A real team can define multiple files, component ownership, API compatibility, performance budgets, native rendering tests and separately authorized contract evolution. The example uses a fictitious checkout, not a real payment system. It is not a model training system or a complete adversarial sandbox.
