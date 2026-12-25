# make           compile every score into build/
# make catalog   update the table of scores in README.md
# make check     check names, data and catalogue without changing anything
# make dist      compile and collect the files to publish in dist/
# make clean     remove everything generated

LILYPOND  ?= lilypond
PYTHON    ?= python3
# Any LilyPond warning (bar checks, invalid properties...) stops the build
LILYFLAGS ?= -dwarning-as-error

SOURCES := $(sort $(shell find scores -name '*.ly'))
COMMON  := $(wildcard common/*.ily)
PDFS    := $(SOURCES:scores/%.ly=build/%.pdf)

.PHONY: all catalog check dist clean
.DELETE_ON_ERROR:

all: $(PDFS)

build/%.pdf: scores/%.ly $(COMMON)
	@mkdir -p $(@D)
	$(LILYPOND) $(LILYFLAGS) --output=build/$* $<

catalog:
	@$(PYTHON) scripts/catalog.py

check:
	@$(PYTHON) scripts/catalog.py --check

dist: all
	@$(PYTHON) scripts/catalog.py --dist

clean:
	rm -rf build dist
