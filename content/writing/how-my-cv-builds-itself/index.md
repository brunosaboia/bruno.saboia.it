---
title: How my CV builds itself
date: 2026-12-18
description: My CV is a build artefact. One JSON file, a Jinja2 template and LaTeX produce every version I send out, and CI publishes them to this site.
tags: [cv, automation, latex]
draft: true
---

I have kept more versions of my CV than I can count: one per country, one per format, one for the portal that only reads plain text. Each started as a copy of the last and drifted from there. Copy-pasting the same facts between documents is exactly the kind of repetition I avoid in code, so I stopped doing it.

My CV is now a build artefact. One JSON file holds every fact about my career, and everything I send out is rendered from it.

## One source, many renderings

The pipeline is short:

```text
cv.json ─► Jinja2 template ─► .tex ─► pdflatex ─► cv.pdf
```

The data lives in a private repository, because it holds personal details. The generator is public: [brunosaboia/cv](https://github.com/brunosaboia/cv). I first wanted LinkedIn to be the source of truth, but it has no usable API for that, and I'd rather own my data anyway.

Two settings decide what a given build looks like:

- **Market** decides *what* is shown. A Swiss CV traditionally carries a photo, date of birth, address and nationality; an international one leaves them out.
- **Layout** decides *how* it is rendered: the typographic version for people, an `ats` version for job portals, and plain text.

They compose, so the Swiss version of the portal layout is one command:

```sh
make build LAYOUT=ats MARKET=switzerland
```

## Why a separate version for job portals

Applicant tracking systems don't read the page. They read the PDF's text layer, roughly in the order it was written, and the typographic layout loses information on the way through.[^ats] Section titles in the margin get interleaved with the first line of text. Dates pushed to the right end up detached from the job they belong to. Hyphenation splits *Kubernetes* into two halves that no longer match the keyword.

The `ats` layout gives all of that up on purpose: one column, strictly linear order, no hyphenation, and every URL printed in full.

## Publishing

When I push a change to the data repository, a GitHub Actions workflow runs the generator's tests, builds every variant and publishes the PDFs. The link on [my CV page](/cv/) always points at the latest build, and the date there comes from that commit.

The plain-text version is built and tested on every run but never published: it is the whole CV in a form that is trivial to scrape.

[^ats]: Workday, Taleo and Greenhouse all work this way. The generator's README lists every trade-off the `ats` layout makes.
