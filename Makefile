MAIN := emil-and-the-midnight-express.ltx
LATEXMK ?= latexmk
.PHONY: all build watch clean distclean check
all: build
build:
	$(LATEXMK) -lualatex $(MAIN)
watch:
	$(LATEXMK) -lualatex -pvc $(MAIN)
clean:
	$(LATEXMK) -c $(MAIN)
distclean:
	$(LATEXMK) -C $(MAIN)
check: build
	texlua build.lua check
