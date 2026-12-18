# ========== CONFIGURATION ==========
# Local builds and CI run the same targets, so what you preview is what ships.
HUGO ?= hugo
# Any Hugo warning fails the build, so a broken template or link never reaches
# the site. STRICT=0 builds anyway, to inspect a problem.
STRICT ?= 1

HUGOFLAGS = --gc --minify --cleanDestinationDir$(if $(filter 1,$(STRICT)), --panicOnWarning)

# ========== TARGETS ==========
.PHONY: serve build clean favicon

# Live preview at http://localhost:1313, drafts included.
serve:
	$(HUGO) server --buildDrafts --disableFastRender

# Production build into public/.
build:
	$(HUGO) $(HUGOFLAGS)

clean:
	rm -rf public resources/_gen .hugo_build.lock

# Redraws static/favicon.* and apple-touch-icon.png from the site's font.
favicon:
	uv run scripts/favicon.py
