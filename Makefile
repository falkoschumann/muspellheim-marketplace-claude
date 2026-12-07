# Claude configuration
#CLAUDE_OPTS := --dry-run

# Make configuration
SHELL := /bin/bash

all: check

check:
	claude plugin validate .claude-plugin/marketplace.json
	for plugin in plugins/*/; do claude plugin validate "$$plugin" || exit 1; done
	prettier --check .

fix:
	prettier --write .

release: check
	git push
	claude plugin tag plugins/muspellheim-shared --push $(CLAUDE_OPTS)
