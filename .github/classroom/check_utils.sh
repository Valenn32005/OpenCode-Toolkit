#!/usr/bin/env bash

fail() {
  printf 'ERROR: %s\n' "$*" >&2
  exit 1
}

require_file() {
  local path="$1"
  [[ -f "$path" ]] || fail "Falta el archivo requerido: $path"
}

require_dir() {
  local path="$1"
  [[ -d "$path" ]] || fail "Falta el directorio requerido: $path"
}

require_literal() {
  local needle="$1"
  local path="$2"
  grep -Fq "$needle" "$path" || fail "No se encontró la cadena esperada en $path: $needle"
}

require_no_tracked_paths() {
  local tracked
  tracked="$(git ls-files -- "$@")"
  if [[ -n "$tracked" ]]; then
    printf 'ERROR: Hay archivos versionados en rutas prohibidas:\n%s\n' "$tracked" >&2
    exit 1
  fi
}

run_check() {
  local label="$1"
  shift

  printf '==> %s\n' "$label"
  if "$@"; then
    printf 'OK: %s\n' "$label"
  else
    local status=$?
    printf 'FALLO: %s (exit %s)\n' "$label" "$status" >&2
    return "$status"
  fi
}
