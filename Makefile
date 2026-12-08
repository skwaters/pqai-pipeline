PYTHON ?= python3
VENV ?= .venv
VENV_PYTHON := $(VENV)/bin/python
SCRIPTS := scripts

.PHONY: validate pending prepare status install test

install:
	$(PYTHON) -m venv $(VENV)
	$(VENV_PYTHON) -m pip install -r requirements.txt

# Prefer venv python when present
ifeq ($(wildcard $(VENV_PYTHON)),$(VENV_PYTHON))
PYTHON := $(VENV_PYTHON)
endif

validate:
	$(PYTHON) $(SCRIPTS)/validate_processed.py

pending:
	$(PYTHON) $(SCRIPTS)/list_pending.py

prepare:
	@test -n "$(RAW)" || (echo 'Usage: make prepare RAW=2026-12-7-eth-community-foundation-dates.txt' >&2; exit 1)
	$(PYTHON) $(SCRIPTS)/prepare_summary.py $(RAW)

status:
	$(PYTHON) $(SCRIPTS)/pipeline_status.py

test:
	$(PYTHON) -m pytest -q
