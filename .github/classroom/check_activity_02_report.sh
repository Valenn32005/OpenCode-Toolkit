#!/usr/bin/env bash

set -euo pipefail

test -f entregas/actividad-02.md
grep -Fq '## Entorno de prueba' entregas/actividad-02.md
grep -Fq '## Proveedores usados' entregas/actividad-02.md
grep -Fq '## Skills creados' entregas/actividad-02.md
grep -Fq '## Sesión compartida' entregas/actividad-02.md
grep -Fq '## Iteraciones realizadas' entregas/actividad-02.md
