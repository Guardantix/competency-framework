ROLE ?= cio
.PHONY: render prompt audit check capabilities
render:
	cd tools && python3 -m competency_tools.cli render $(ROLE)
prompt:
	cd tools && python3 -m competency_tools.cli prompt $(ROLE)
audit:
	cd tools && python3 -m competency_tools.cli audit $(ROLE)
check:
	cd tools && python3 -m pytest -q && ruff check . && python3 -m competency_tools.cli audit $(ROLE)
capabilities:
	cd tools && python3 -m competency_tools.cli capabilities validate $(ROLE)
