# Make configuration
SHELL := /bin/bash

all: check

check:
	claude plugin validate .claude-plugin/marketplace.json
	for plugin in plugins/*/; do claude plugin validate --strict "$$plugin" || exit 1; done
	prettier --check .

fix:
	prettier --write .

release: check
	claude plugin tag plugins/muspellheim-shared
