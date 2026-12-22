#!/usr/bin/env bash

set -euo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PYTHON="${PYTHON:-python3}"
RUN_FLAKE8=1

for argument in "$@"; do
    case "$argument" in
        --no-flake8)
            RUN_FLAKE8=0
            ;;
        -h|--help)
            printf 'Uso: ./run_test.sh [--no-flake8]\n'
            exit 0
            ;;
        *)
            printf 'Argumento desconocido: %s\n' "$argument" >&2
            exit 2
            ;;
    esac
done

cd "$ROOT"
export PYTHONDONTWRITEBYTECODE=1
TEMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TEMP_DIR"' EXIT

"$PYTHON" -c 'import sys; sys.exit(sys.version_info < (3, 10))'
"$PYTHON" -c 'import torch; print(f"PyTorch {torch.__version__}")'
"$PYTHON" - <<'PY'
import pathlib

for source in pathlib.Path(".").glob("**/*.py"):
    if "build" not in source.parts and "dist" not in source.parts:
        compile(source.read_text(), str(source), "exec")
PY
printf '[OK] Python, PyTorch y sintaxis\n'

if [[ "$RUN_FLAKE8" -eq 1 ]]; then
    if "$PYTHON" -m flake8 --version >/dev/null 2>&1; then
        "$PYTHON" -m flake8 ship_model.py ex00 ex01 ex02 ex03 ex04
        printf '[OK] flake8\n'
    else
        printf '[AVISO] flake8 no está instalado; se omite el estilo.\n'
    fi
fi

"$PYTHON" ex00/checkpoint.py
printf '[OK] Exercise 00 · checkpoint y recarga exacta\n'

finetune_output="$("$PYTHON" ex01/finetune.py)"
printf '%s\n' "$finetune_output"
before_accuracy="$(
    awk -F': ' '/Accuracy before fine-tuning:/ {print $2}' \
        <<<"$finetune_output"
)"
after_accuracy="$(
    awk -F': ' '/Accuracy after fine-tuning/ {print $2}' \
        <<<"$finetune_output"
)"
"$PYTHON" -c \
    'import sys; sys.exit(float(sys.argv[2]) <= float(sys.argv[1]))' \
    "$before_accuracy" "$after_accuracy"
printf '[OK] Exercise 01 · accuracy mejora tras fine-tuning\n'

"$PYTHON" - "$TEMP_DIR/sample.pt" <<'PY'
import sys
import torch

torch.save(torch.tensor([0.2, 1.4]), sys.argv[1])
PY
cli_output="$("$PYTHON" ex02/predict.py "$TEMP_DIR/sample.pt")"
grep -Fq 'Predicted class:' <<<"$cli_output"
printf '%s\n' "$cli_output"
printf '[OK] Exercise 02 · predicción CLI\n'

if "$PYTHON" ex02/predict.py >"$TEMP_DIR/no_args.txt" 2>&1; then
    printf '[ERROR] CLI debe fallar si falta el argumento.\n' >&2
    exit 1
fi
grep -Fq 'AssertionError: usage: python predict.py <input_file>' \
    "$TEMP_DIR/no_args.txt"
if "$PYTHON" ex02/predict.py "$TEMP_DIR/missing.pt" \
    >"$TEMP_DIR/missing_input.txt" 2>&1; then
    printf '[ERROR] CLI debe fallar si falta el archivo de entrada.\n' >&2
    exit 1
fi
grep -Fq 'AssertionError:' "$TEMP_DIR/missing_input.txt"
printf '[OK] Exercise 02 · errores de argumentos y archivo\n'

report_output="$("$PYTHON" ex03/report.py)"
grep -Fq 'Accuracy:' <<<"$report_output"
grep -Fq 'Parameters:' <<<"$report_output"
grep -Fq 'Checkpoint size:' <<<"$report_output"
grep -Fq 'Average latency:' <<<"$report_output"
printf '%s\n' "$report_output"
printf '[OK] Exercise 03 · accuracy, tamaño, parámetros y latencia\n'

"$PYTHON" ex04/prepare_package.py
"$PYTHON" -m pip wheel \
    --no-deps \
    --no-build-isolation \
    --wheel-dir "$TEMP_DIR/wheels" \
    ./ex04
wheel_path="$TEMP_DIR/wheels/dl_predictor-0.0.1-py3-none-any.whl"
test -f "$wheel_path"
"$PYTHON" -m pip install \
    --no-deps \
    --target "$TEMP_DIR/installed" \
    "$wheel_path" >/dev/null
PYTHONPATH="$TEMP_DIR/installed" "$PYTHON" - <<'PY'
from importlib.metadata import distribution

from dl_predictor import predict

result = predict([0.2, -0.4])
assert isinstance(result, int)
assert result in range(3)
print(f"Installed package prediction: {result}")
metadata = distribution("dl_predictor").metadata
assert metadata["Name"] == "dl_predictor"
assert metadata["Version"] == "0.0.1"
assert "torch" in metadata.get_all("Requires-Dist")
print(f"Installed package: {metadata['Name']} {metadata['Version']}")
PY
"$PYTHON" -m pip list --path "$TEMP_DIR/installed" |
    grep -Fq 'dl_predictor'
printf '[OK] Exercise 04 · wheel instalado, metadata y API predict\n'

printf '\nTodas las comprobaciones locales han terminado correctamente.\n'
