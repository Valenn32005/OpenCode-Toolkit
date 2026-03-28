#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd "$script_dir/../.." && pwd)"

# shellcheck source=.github/classroom/check_utils.sh
source "$script_dir/check_utils.sh"

cd "$repo_root"

require_literal 'pull request especial titulado `Feedback`' README.md
require_literal 'Ese pull request no debe cerrarse.' README.md
