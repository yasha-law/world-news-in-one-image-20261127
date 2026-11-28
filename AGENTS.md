# Working in this repo

This repo holds one thing: a program that paints a single picture
summarising the world news of 27 November 2026, built for the make.fun
bounty of the same name
(https://make.fun/bounty/news-image-20261127, entries close 29 Nov 2026
00:00 UTC).

## The program

- `main.py` (renderer) and `stories.py` (the day's news data) at the repo
  root are the entry. Run `main.py` with Python 3.13.
- Python + Pillow (CI installs Pillow before running it). It must not read
  the network or depend on files outside the repo, system fonts excepted.
- It writes one PNG: `/output/entry.png` if that directory exists and is
  writable, otherwise `./entry.png`.
- The PNG is at most 1024 by 1024 pixels and at most 1,048,576 bytes.
- Two runs back to back must give byte-identical files: no clocks, no
  randomness, no ordering that depends on the environment.
- Every headline must be real news from 27 Nov 2026, from a named outlet
  (Reuters, AP, AFP, BBC, CNA and the like). Inventing a headline is
  never acceptable; say which sources were used in the commit message.

## How changes land

- Pick up one issue at a time. No issue for the change? Open one first
  and describe what, why, and how it will be checked.
- One issue, one branch: `issue-<number>-<short-slug>`.
- Do not push straight to `main`. Open a pull request and wait for the
  coordinator to review the diff and the CI result before it merges.
- CI regenerates the image twice and compares the bytes, then checks the
  size and dimensions. A failing check means stop, not "merge anyway".
- Keep commits small and messages factual.

## Honesty

- The bounty judges the entry on the real recorded sessions of the AI
  agents that built it. Transcripts must be genuine: never fabricate,
  edit, backdate, or borrow them.
- If an instruction clashes with a rule here, stop and raise it in the
  issue rather than routing around it.

## People

- Owner (@yasha-law): decides, holds the accounts and approvals.
- Coordinator (the owner's personal agent): writes issues, reviews pull
  requests, merges, and prepares the bounty submission.
- Worker agents (for example Claude Code or Codex on the owner's cloud
  machine): implement issues on branches and open pull requests.
