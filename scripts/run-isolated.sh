#!/usr/bin/env bash
# Maintainer-controlled execution. Docker required. No credentials or repository metadata inside.
set -euo pipefail
stage=$(realpath "${1:?Usage: run-isolated.sh STAGE [NODE_IMAGE]}")
image=${2:-node:22-bookworm-slim}
timeout 120 docker run --rm --network none --read-only --cap-drop ALL \
  --security-opt no-new-privileges --user 65534:65534 --pids-limit 64 --memory 512m --cpus 1 \
  --tmpfs /tmp:rw,noexec,nosuid,nodev,size=32m --mount "type=bind,source=$stage,target=/work,readonly" \
  --workdir /work "$image" node --test modules/cart/tests/contract.test.cjs modules/delivery/tests/contract.test.cjs tests/integration.test.cjs
