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
	@for plugin in plugins/*/; do \
		tag=$$(jq -er '"\(.name)--v\(.version)"' "$$plugin/.claude-plugin/plugin.json") || exit 1; \
		if git rev-parse -q --verify "refs/tags/$$tag" >/dev/null; then \
			echo "Skip $$tag, already tagged"; \
		else \
			claude plugin tag "$$plugin" || exit 1; \
		fi; \
	done
