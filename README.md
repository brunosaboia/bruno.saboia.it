# bruno.saboia.it

My personal site: writing, papers, projects and a page about me. It's built with [Hugo](https://gohugo.io/) and published to GitHub Pages by [the deploy workflow](.github/workflows/deploy.yaml).

## Working on it

You need Hugo extended 0.172.4, the version CI pins.

```sh
make serve    # preview at http://localhost:1313, drafts included
make build    # production build into public/; any Hugo warning fails it
make build STRICT=0    # build despite warnings, to inspect them
```

New posts start from the archetype:

```sh
hugo new content writing/my-post/index.md
```

A post is a draft until you remove `draft: true`. Set `updated:` to show an update date, and `language: pt-BR` for a post in Portuguese. Pictures go in the post's folder; the build publishes only resized WebP copies, so originals and their EXIF data stay out of the site.

## Where things come from

- **The CV PDFs** live on saboia.it, in [saboia-it/saboia-it.github.io](https://github.com/saboia-it/saboia-it.github.io), which `brunosaboia/cv-data` updates. This site only links to them. The CV page asks the GitHub API when `cv.pdf` last changed; a daily build keeps that date current.
- **Projects and papers** are listed from `data/projects.yaml` and `data/papers.yaml`.
- **The photo** is `assets/images/alpenglow.jpg`. Hugo makes the AVIF and WebP sizes and the link-preview crop.
- **The favicon** is a JetBrains Mono "B", drawn by `scripts/favicon.py`. Run `make favicon` (needs [uv](https://docs.astral.sh/uv/)) to redraw it.

## Fonts

Both fonts are self-hosted under the SIL Open Font License; the licences are in `static/fonts/`. Each face is split into a core file (Latin-1 and punctuation) and an `-ext` file (Latin Extended-A, Greek and symbols) that browsers fetch only when a page uses those characters.

**JetBrains Mono 2.304**, from [JetBrainsMono-2.304.zip](https://github.com/JetBrains/JetBrainsMono/releases/download/v2.304/JetBrainsMono-2.304.zip) (sha256 `6f6376c6ed2960ea8a963cd7387ec9d76e3f629125bc33d1fdcd7eb7012f7bbf`):

```sh
CORE='U+0000-00FF,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2190-2193,U+21A9,U+2212,U+2215'
EXT='U+0100-017F,U+0192,U+0218-021B,U+0300-036F,U+0370-03FF,U+2116,U+221E,U+2248,U+2260,U+2264-2265,U+2500-259F,U+25A0-25FF'
ft='uvx --from fonttools --with brotli'

$ft fonttools varLib.instancer 'JetBrainsMono[wght].ttf' wght=300:600 -o mono.ttf
$ft fonttools varLib.instancer 'JetBrainsMono-Italic[wght].ttf' wght=400 -o mono-italic.ttf
sub() { $ft pyftsubset "$1" --unicodes="$2" --layout-features=ccmp,locl,case,mark,mkmk,zero \
	--no-hinting --flavor=woff2 --output-file="$3"; }
sub mono.ttf "$CORE" jetbrains-mono.woff2
sub mono.ttf "$EXT" jetbrains-mono-ext.woff2
sub mono-italic.ttf "$CORE" jetbrains-mono-italic.woff2
sub mono-italic.ttf "$EXT" jetbrains-mono-italic-ext.woff2
```

Code ligatures (`calt`) are left out: they would double the core file.

**Source Serif 4.005**, from Adobe's [desktop zip](https://github.com/adobe-fonts/source-serif/releases/download/4.005R/source-serif-4.005_Desktop.zip) (sha256 `549fdb8f9a682bd06944298621404969f6de77c2e422ff3b8244a1dcd6a0c425`), files `VAR/SourceSerif4Variable-Roman.ttf` and `VAR/SourceSerif4Variable-Italic.ttf`. The same steps apply, with the same unicode ranges:

- Roman: `wght=400:600 opsz=12:36`.
- Italic: pinned at `wght=400 opsz=20`.
- Layout features: `ccmp,locl,case,kern,mark,mkmk,liga,lnum,onum,pnum,tnum,frac,numr,dnom,sups`.
