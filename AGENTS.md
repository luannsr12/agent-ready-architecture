# Agent operating instructions

This file is the entry point for any model, provider or human implementer.

1. Read README.md and docs/architecture.md, then the target module's `agent/AGENTS.md`, `contract.md` and `scope.json`.
2. Explain the requested change, existing invariants and intended files before editing. If the request conflicts with a contract, stop and request a maintainer decision.
3. Read any project source needed for context. Write only to the exact files authorized by the task and scope manifest. Never edit tests, contracts, workflow files, policy scripts, dependency manifests or another module.
4. Implement the smallest sufficient change. No unrelated refactor, new dependency, network call or architecture change.
5. Run `npm test` and `npm run test:policy`; report the actual output and changed paths. Do not claim native or visual tests were executed if they were not.
6. Submit the patch for independent validation. A passing test is not permission to merge. The maintainer owns contracts and scope grants.

These instructions are guidance, not a security boundary. Enforce permissions outside the model.
