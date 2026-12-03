PYTHON ?= python3
LATEXMK ?= latexmk
BUILD_DIR ?= .build

.PHONY: verify pdf checksums clean

verify:
	$(PYTHON) verification/verify_pii_obstruction.py
	$(PYTHON) verification/verify_prime_sieve.py
	$(PYTHON) verification/verify_checksums.py

pdf:
	mkdir -p "$(BUILD_DIR)/paper" "$(BUILD_DIR)/liouvillian"
	cd paper && $(LATEXMK) -pdf -interaction=nonstopmode -halt-on-error -outdir="$(abspath $(BUILD_DIR))/paper" main.tex
	cd liouvillian && $(LATEXMK) -pdf -interaction=nonstopmode -halt-on-error -outdir="$(abspath $(BUILD_DIR))/liouvillian" main.tex

checksums:
	$(PYTHON) verification/verify_checksums.py --write

clean:
	$(LATEXMK) -c -outdir="$(abspath $(BUILD_DIR))/paper" paper/main.tex
	$(LATEXMK) -c -outdir="$(abspath $(BUILD_DIR))/liouvillian" liouvillian/main.tex
