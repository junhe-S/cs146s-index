# CS146S — The Modern Software Developer: an unofficial index

A structured index of Stanford's **CS146S: The Modern Software Developer**, a course on
AI-native software development. The official site is <https://themodernsoftware.dev/>.

This is **not** an official course resource and is not affiliated with Stanford University
or the course staff. See [Attribution](#attribution).

## Why this exists

The course site renders its syllabus and FAQ as client-side tabs, so the week-by-week
schedule, the reading list and the FAQ answers are not in the page's HTML — they are not
indexed by search engines and are awkward to read, diff or cite. This repo extracts that
data into plain Markdown and puts the two offerings side by side, which makes a year of
movement in the field legible at a glance.

## Contents

| Path | What's in it |
|---|---|
| [`syllabus/fall2026.md`](syllabus/fall2026.md) | Fall 2026 schedule: weekly topics, readings, each session's subject and guest |
| [`syllabus/fall2025.md`](syllabus/fall2025.md) | Fall 2025 schedule, including the per-week assignment repos |
| [`reading-list.md`](reading-list.md) | All 76 assigned readings from both offerings, as links to the originals |
| [`materials.md`](materials.md) | Direct links to the published slide decks, prompt/skill folders and transcripts |
| `slides/` | The 14 published lecture decks, exported as PDF |
| `transcripts/` | The 3 published lecture transcripts |
| `prompts/` | Six Claude Code internals captured in the Week 1 harness teardown |
| `skills/` | The RePPIT workflow as six agent skills, from Week 2 |
| `code/` | `coding_agent_from_scratch.py` — the 192-line agent built in Week 1 |
| [`tools/parse.py`](tools/parse.py) | The schedule extractor, so anyone can regenerate the Markdown |
| `tools/drive_walk.py` | Scraper for the course's public Drive folders |
| `tools/schedule-*.js` | The raw schedule object literals the extractor reads |

### The Week 1 teardown, in particular

`prompts/` is the most interesting thing the course has published. In the Week 1 Thursday
lecture the class ran Claude Code through an intercepting proxy and read the resulting
request payloads: `system_prompt.md`, `tool_list.md` (~40 built-in tools), plus the
`subagent_prompt`, `plan_mode`, `compaction` and config-file material that the harness
injects. The accompanying transcript walks through it block by block, and the lecture's
framing is worth keeping: everything in a tool's definition — name, description, argument
types, docstring — is injected into the context window on every request, which is why
loading too many MCP servers degrades the agent.

## Course at a glance

3 units · Tue/Thu 5:30–6:20 PM · instructor **Mihail Eric** · Head TA **Isaac Kan** ·
TAs **Vijay Daita**, **Patrick Hua**.

Prerequisites are CS111/CS161-equivalent programming experience (CS221/229 recommended);
the FAQ puts the workload at 10–12 hours/week and says auditing is open to Stanford
students and staff, without graded work.

The course describes itself as examining

> the emerging practices and technologies behind AI-native software development, including
> MCP, agent skills, spec-driven development, loop engineering, and the software factory.

### Grading

| | Fall 2025 | Fall 2026 |
|---|---|---|
| Final Project | 80% | 50% |
| Weekly Assignments | 15% | 15% |
| **Open Source Contributions** | — | **30%** |
| Class Participation | 5% | 5% |

The 30% open-source component is the course's most distinctive design choice. It maps onto
the OSS partners listed on the site — Browserbase, HeyGen, CopilotKit, Semgrep, OpenHands,
Milvus, marimo, pi.dev, CrewAI, Warp, Vercel, cmux, Arize Phoenix, Unsloth, Anyscale — and
credit depends on getting a PR merged into the partner's main branch. Partner maintainers
review the submissions as volunteers, and the course is explicit that low-effort
AI-generated PRs do not count.

## What changed between the two offerings

Reading the two syllabi together is the most useful thing in this repo.

**Dropped**

- *The AI IDE* — an entire week in 2025
- *The Modern Terminal*
- *Automated UI and App Building*

**Demoted**

- MCP went from a full week plus its own assignment in 2025 to a single bullet under Week 2
  in 2026.

**Added** — all of it about operating at scale

- *Agent-Ready Codebases* — auditing and scoring a repo for how well agents can work in it
- *Background Agents* — asynchronous agent fleets, issue-to-PR pipelines
- *The Software Factory* — as an operating model
- *The AI-Native Team* — MCP portals, LLM gateways, model routing, cost control

**Deepened**

- Week 1 moved from "what an LLM is and how to prompt it" to building a coding agent in
  ~200 lines and then reading a production agent's system prompt and tool definitions line
  by line.

The through-line: the course shifted from *how to use an AI editor well* to *how to run a
fleet of agents against a codebase continuously*. Tool-specific weeks gave way to questions
about repository design, review, security and organizational adoption.

### Guest speakers

Fall 2026: Lee Robinson (SpaceX), **Boris Cherny** (creator of Claude Code, Anthropic),
Eno Reyes (CTO, Factory), Silas Alberti (Chief Research Officer, Cognition), Isaac Evans
(CEO, Semgrep), Rajesh Bhatia (Cloudflare), Michele Catasta (President, Replit).

Fall 2025 also included Zach Lloyd (CEO, Warp), Tomas Reimers (CPO, Graphite), Gaspar
Garcia (Vercel) and Martin Casado (a16z).

## Reproducing

```sh
curl -sL https://themodernsoftware.dev/ -o index.html
# follow the /_next/static/chunks/*.js reference containing the schedule arrays, then:
python3 tools/parse.py tools/schedule-fall2026.js "CS146S Fall 2026"
```

The schedule and FAQ data live in a single client-side chunk; `tools/parse.py` tokenizes the
JavaScript object literal without evaluating it.

## Attribution

All course content — the syllabus, readings, slide decks and transcripts — is the work of
Mihail Eric and the CS146S course staff at Stanford University, published at
<https://themodernsoftware.dev/>. This repository reorganizes publicly served material and
links to the originals; it claims no rights over any of it. The commentary in this README is
my own.

If you are affiliated with the course and would like anything here changed or removed, open
an issue and I will take care of it.
