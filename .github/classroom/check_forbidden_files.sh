#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd "$script_dir/../.." && pwd)"

# shellcheck source=.github/classroom/check_utils.sh
source "$script_dir/check_utils.sh"

cd "$repo_root"

require_no_tracked_paths .course scripts/course
