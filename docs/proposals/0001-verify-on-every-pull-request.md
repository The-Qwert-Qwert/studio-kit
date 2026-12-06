# 0001 — Run `npm run verify` on every pull request

Status: proposal · Author: producer · Date: 2026-12-06 · Decision it needs: approve, change, or reject
How it lands: a PR whose only job is this file. Merged = approved.

## What changes

One workflow file, `.github/workflows/verify.yml`, that runs `npm run verify` on every pull
request and on `main`. It reports as a check on the PR. Nothing in the kit changes; this only
decides *who* runs a command that already exists.

## Why now

D8 makes the PR the gate: an approval by the owning role is the signature. The gate has two
requirements — the artefact and `npm run verify` — and only the first one is visible to the
reviewer. `verify` now checks the environment, banned names, **the script against its schema**
and the shot list against its own, then typechecks. A reviewer reading a diff cannot see
whether `script.json` still validates; today the only proof is a sentence in the PR body
saying "ran verify, it passed".

The failure is not hypothetical: this exact gap is why nothing was validating `script.json`
until a new artefact was added by hand this week, and why the schema could sit on another
project's numbers without anyone noticing.

## What it costs

- **Money:** none. GitHub Actions is free for public repositories at this size; the workflow
  runs for ~2 minutes.
- **Time:** one file, one PR. Every later PR waits ~2 minutes before its check turns green.
- **Maintenance:** the Node version in the workflow is a second place where "Node 20" lives.
  It is pinned to 20 and `REQUIRED.md` names the same floor; a bump is one line in two files.
- **Reversibility:** delete the file, or disable the check in the branch rules. One commit.

## What it touches

A new `.github/workflows/verify.yml`. No document changes. If approved, `README.md` gains one
line saying the check runs on the PR, and `REQUIREMENTS.md` gains a row for it.

## What it does not do

It does not run a render, does not measure voice-over, does not check the palette against D5,
and does not make the check *required* — that is a repository setting the owner sets after the
workflow exists. It also does not review the work: a green check is not an approval, and D8's
signature stays a human approval.

## How we would know it worked

The next stage PR — the script — shows a `verify` check that fails when `script.json` is
broken and passes when it is not. Checked once, on that PR, before it is merged.

## If it is rejected

The cheapest alternative: every PR body carries a pasted `npm run verify` output, and the
reviewer rejects a PR that does not. Weaker (a paste can be stale or from another branch) but
free and needs no new thing.
