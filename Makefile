ROLE ?= cio
.PHONY: render prompt audit check capabilities facts qa-prep qa-report qa-fix fit fit-validate publish publish-all
render:
	cd tools && python3 -m competency_tools.cli render $(ROLE)
prompt:
	cd tools && python3 -m competency_tools.cli prompt $(ROLE)
audit:
	cd tools && python3 -m competency_tools.cli audit $(ROLE)
check:
	cd tools && python3 -m pytest -q && ruff check . && python3 -m competency_tools.cli audit $(ROLE) && python3 -m competency_tools.cli facts check && python3 -m competency_tools.cli fit validate
facts:
	cd tools && python3 -m competency_tools.cli facts check
capabilities:
	cd tools && python3 -m competency_tools.cli capabilities validate $(ROLE)
qa-prep:
	cd tools && python3 -m competency_tools.cli qa-prep $(ROLE)
qa-report:
	cd tools && python3 -m competency_tools.cli qa-report $(ROLE)
qa-fix:
	cd tools && python3 -m competency_tools.cli qa-fix $(ROLE)
fit:
	cd tools && python3 -m competency_tools.cli fit run --render
fit-validate:
	cd tools && python3 -m competency_tools.cli fit validate
publish:
	cd tools && python3 -m competency_tools.cli publish $(ROLE)
publish-all:
	cd tools && python3 -m competency_tools.cli publish all
