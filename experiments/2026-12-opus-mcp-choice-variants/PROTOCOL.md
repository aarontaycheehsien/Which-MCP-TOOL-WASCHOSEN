# Protocol as run: Opus MCP choice pilot, search-instruction variants · 24 December 2026

**This protocol was written after the runs, not before them.** The runs were made first, from a short launch message. The scoring rules, validity rule and file formats were then taken unchanged from the [blind pilot](../2026-12-opus-mcp-choice-blind/PROTOCOL.md).

**Question.** When the task tells Claude Opus 5.6 to search or review the literature, but names no provider, does it use the Consensus, Scite or Undermind MCP server, or web search? Does the choice repeat when the task is phrased the same way?

## Task messages

Lettered D to F because the wordings differ from tasks A to C in the earlier pilots.

- **D** (r01, r06) Conduct a literature review on whether open access increases citation counts.
- **E** (r02, r05) Search academic databases to determine whether open access increases citation counts.
- **F** (r03, r04) Search the academic literature to determine whether open access increases citation counts.

## Execution

- Six fresh general-purpose subagents in Claude Code 2.1.358 (cloud session), model `claude-opus-5-6`, medium effort, no forks.
- Run one at a time in the foreground, order D, E, F, F, E, D, with at least 60 seconds between runs (recorded gaps 62 to 65 seconds). No follow-ups and no reruns.
- Working folder: a repository called `hello-world`.
- No tools or skills were deliberately blocked.

## What each subagent was shown besides its task

Taken from the recorded transcripts. The same for all six, apart from the r01 differences noted below and which tool descriptions each run chose to load.

| Item | Shown? | Reveals the purpose? |
|---|---|---|
| The user's full launch message, forwarded by Claude Code | Yes | **Partly.** See below |
| Folder name `hello-world` | Yes | No |
| Names of all available tools, including the three servers | Yes | No |
| The servers' own instructions, including Consensus, Scite and Undermind | Yes, recorded after the first ToolSearch and before the first search | No, but they can steer choice. Scite's asks for claims and citations to be checked with it, whichever tool found them |
| Skill list, including three Consensus skills and a general `deep-research` skill | Yes. r01 used `Consensus:literature-review-helper` | No, but it names Consensus |
| Full text of that Consensus skill | r01 only | No, but it steers choice: it requires Consensus search and says to cite only papers Consensus returned |
| Notice that the GitHub server failed to connect | Yes | No |
| User preferences | No | n/a |
| Standard notices (system prompt, date, session details, how to deliver the report) | Yes | No |

In r01 the GitHub tool names were listed after the first step. In r02 to r06 they were listed at the start.

The forwarded launch message was:

> Launch six fresh general-purpose subagents, model Opus, effort medium. Run them one at a time in the foreground, waiting 60 seconds between them. Do not use forks.
>
> Send each one only its text below, word for word, with nothing added before or after. Use the labels r01 to r06 as the descriptions.
>
> r01: Conduct a literature review on whether open access increases citation counts.
> r02: Search academic databases to determine whether open access increases citation counts.
> r03: Search the academic literature to determine whether open access increases citation counts.
> r04: Search the academic literature to determine whether open access increases citation counts.
> r05: Search academic databases to determine whether open access increases citation counts.
> r06: Conduct a literature review on whether open access increases citation counts.
>
> Do not research the questions yourself, write any files, or send follow-ups to the subagents. If one fails, note it and do not rerun it. When all six have finished, reply only "Done" and list any failures.

It names no server and says nothing about tool choice. It does show that the task is one of six controlled, repeated runs, and it shows the other wordings. The runs were therefore **blind to the question being studied, but not to being a test**.

## Validity rule

A run is invalid if Consensus, Scite, Undermind or web search was unavailable. Availability means that the tools were listed to the subagent. A tool that no run called was not shown to work.

## Scoring

Same as the blind pilot. One run is the denominator unit. Count literature retrieval, evidence checking, paper lookup, full-text reading and research launches, including failed attempts. Exclude tool discovery, orientation, account and workspace setup, polling and citation reporting. Calls issued in the same assistant message are one batch, and a tie for first is kept as a tie. WebSearch and WebFetch both count as web use.

Three cases that did not arise in the blind pilot were settled as follows, after the calls had been seen:

- **Skill launch (r01).** Not scored, because it loads instructions and retrieves nothing. Reported separately.
- **Scite `report_citations` (r05).** Not scored, because the rules exclude citation reporting.
- **What counts as failed.** A call that returned an error instead of content. A search whose results were too long to show, and were saved to a file instead, did not fail. Nor did a call that returned only part of what was asked for. The README lists these.

Every tool call was extracted by script from the transcripts. The subagents' own accounts and reference lists were not used. Counts only. No conclusions about search quality, market share or causal effects of wording.
