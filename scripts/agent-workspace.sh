#!/usr/bin/env bash
# Create a clean workspace from a trusted commit, then mount only one writable implementation file.
# The maintainer supplies an agent container image. No host shell, .git or Docker socket is exposed.
set -euo pipefail
module=${1:?Usage: agent-workspace.sh cart|delivery AGENT_IMAGE WORKSPACE_DIR [command...]}
image=${2:?Agent container image required}
workspace=$(realpath -m "${3:?New workspace directory required}")
shift 3
case "$module" in cart|delivery) ;; *) echo 'Unknown module' >&2; exit 1;; esac
mkdir "$workspace"
git archive HEAD | tar -x -C "$workspace"
file="$workspace/modules/$module/src/index.js"
# Use host UID so a non-root agent can write the one authorized bind mount.
docker run --rm -it --read-only --network none --cap-drop ALL --security-opt no-new-privileges \
  --user "$(id -u):$(id -g)" --pids-limit 128 --memory 1g --tmpfs /tmp:rw,nosuid,nodev,size=128m \
  --mount "type=bind,source=$workspace,target=/work,readonly" \
  --mount "type=bind,source=$file,target=/work/modules/$module/src/index.js" \
  --workdir /work -e HOME=/tmp "$image" "$@"
