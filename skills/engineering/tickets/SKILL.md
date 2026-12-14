---
name: tickets
description: "List existing issues on the project's tracker as a table: number, title, a tick when closed, status, and a two-line description under each, open issues by default, filtered by whatever the user adds. Use when the user asks to see, list or filter issues or tickets ('what's open?', 'show the bugs', 'tickets ready for agent'). Creating tickets is to-tickets."
---

# Tickets

A read-only view of the issue tracker. Fetch, filter, print the table. Change nothing on the tracker: no labels, comments or closes.

## Find the tracker

Use the issue tracker the repo's agent docs configure (`/setup-chimp-skills` writes it). With no config, use GitHub when the repo has a GitHub remote, else a `.scratch/` folder of local Markdown issues, else tell the user to run `/setup-chimp-skills`.

On GitHub, confirm the target before fetching: `gh repo view --json nameWithOwner`. In a fork, `gh` can resolve to the parent repo, which lists someone else's issues. When the result is not the user's own remote (the one `git remote -v` shows as `origin`, or the one the current branch tracks), pass `--repo <owner>/<name>` on every call. If issues are disabled there, say so in one line and stop.

## Filter

Whatever the user typed after `/tickets` is the filter, in their words. Plain `/tickets` means open issues, newest first, up to 30. Translate the words into the tracker's own query; on GitHub that is `gh issue list` flags plus `--search`:

| They type | Query |
| --- | --- |
| nothing | `--state open` |
| `closed`, `all` | `--state closed`, `--state all` |
| a label or triage state (`bug`, `ready-for-agent`) | `--label <name>`, mapped through the repo's triage-label table |
| `mine`, `@alice` | `--assignee @me`, `--assignee alice` |
| `by alice` | `--author alice` |
| `#12 #15` | just those issues |
| a number (`50`, `all of them`) | `--limit` |
| anything else | `--search "<words>"` |

Fetch with `--json number,title,labels,state,stateReason,body`, and ask for one more than the limit so you know whether more exist. When a word could mean two things (`bug` as a label or as a search term), pick the label if one by that name exists.

## Table

A box-drawn table for the terminal: one row per issue (`#`, Title, Closed, Status), and under it a row spanning all four columns with the description. [`render.py`](render.py) draws it, so the borders always line up. Build one JSON object per issue and pipe the array in:

```bash
python3 <this skill's folder>/render.py <<'EOF'
[{"number": 42, "title": "...", "closed": false, "status": "ready-for-agent, bug", "description": "..."}]
EOF
```

- **closed**: `true` when the issue is closed, for any reason; the script draws a tick.
- **status**: the issue's triage state label first if it has one (`needs-triage`, `ready-for-agent`, ...), then every other label, comma-separated. With no labels at all, `open`, `closed` or `not planned`.
- **description**: one or two sentences saying what the issue is about, written from its body in your own words. Skip boilerplate (an AI disclaimer, template headings, checklists). Leave it `""` for an empty body; the script prints `(no description)`.

The user does not see tool output, so copy the script's output verbatim into your reply inside a fenced `text` block, leading spaces included. The script sizes the table to the user's terminal (one space each side), truncates long titles and wraps descriptions at two lines. Where `python3` is missing, draw the same shape by hand:

```text
┌─────┬────────────────────────────┬────────┬──────────────────────┐
│ #   │ Title                      │ Closed │ Status               │
├─────┼────────────────────────────┼────────┼──────────────────────┤
│ #42 │ Login fails on Safari 17   │        │ ready-for-agent, bug │
├─────┴────────────────────────────┴────────┴──────────────────────┤
│ Safari 17 drops the session cookie on the SSO redirect, so users │
│ land back on the login page.                                     │
├─────┬────────────────────────────┬────────┬──────────────────────┤
│ #39 │ Add CSV export to reports  │   ✓    │ not planned          │
├─────┴────────────────────────────┴────────┴──────────────────────┤
│ Users want the filtered report table as a CSV download.          │
└──────────────────────────────────────────────────────────────────┘
```

Under the block, one line: the count and the filter used (`12 open issues`, `Showing 30 of 30+ open issues; add a filter or a bigger number for more`). No result is `No open issues.`, or the filter that matched nothing.
