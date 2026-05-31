ROLE ?= cio
.PHONY: render audit check capabilities
render:
	cd tools && python3 -m competency_tools.cli render $(ROLE)
audit:
	cd tools && python3 -m competency_tools.cli audit $(ROLE)
check:
	cd tools && python3 -m pytest -q && ruff check . && python3 -m competency_tools.cli audit $(ROLE)
capabilities:
	cd tools && python3 -m competency_tools.cli capabilities validate $(ROLE)
