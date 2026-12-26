#!/bin/bash
# Create the virtual environment if needed, then start the app.
set -e
cd "$(dirname "${BASH_SOURCE[0]}")"
[ -x .venv/bin/python ] || python3 -m venv .venv
.venv/bin/python -m pip install -q --disable-pip-version-check -r requirements.txt
exec .venv/bin/python -m hand_tracking "$@"
