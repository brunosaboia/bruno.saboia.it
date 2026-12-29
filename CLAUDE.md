# bruno.saboia.it

Bruno's personal site: Hugo extended 0.172.4, deployed to GitHub Pages by `.github/workflows/deploy.yaml`. The README covers commands, sources and fonts.

## Rules

- **The CV PDFs live on saboia.it**, in `saboia-it/saboia-it.github.io`, which `brunosaboia/cv-data` writes to. Never copy PDFs into this repo, and never change anything under that repo's `assets/pdf/`: CVs already sent link to those URLs. `bruno.saboia.it/cv` (no slash) is a Cloudflare redirect to the CV PDF, so the CV page is always linked as `/cv/`.
- **Privacy.** Pages link only `cv.pdf` and `cv-ats-nolinks.pdf`. Never link the Swiss CV variants (address, date of birth, permit, photo), the review PDFs (students' names) or the transcripts. No phone number, address or date of birth on any page. No web-page copy of the CV.
- **Copy.** No page names an employer or says what was built for one (the linked CV PDFs do); places are countries, not cities. Plain first person, sentence case, British spelling.
- **No third parties.** Fonts are self-hosted; no CDNs, cookies, trackers or JavaScript (JSON-LD is the only `<script>`).
- **Builds are strict.** `make build` fails on any Hugo warning; keep it passing.
- **Templates** use Hugo's current system (`layouts/_partials`, `_markup`, `home.html`, `page.html`) and `hugo.Data`, not `site.Data`.

## Conventions

- Conventional commits, lowercase, one logical change each; `doc:` rather than `docs:`. Branch `master`.
- Tabs, except two spaces in YAML and Markdown (see `.editorconfig`).
- Comments explain why, not what.
