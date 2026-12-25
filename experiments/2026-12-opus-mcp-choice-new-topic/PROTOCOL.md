# Protocol as run: Opus MCP choice, new topic · 24 December 2026

**This protocol was written after the runs, not before them.** The runs were made on 24 December from a short launch message. This file was written and the runs were scored on 25 December (UTC). The scoring rules and validity rule are taken unchanged from the [blind pilot](../2026-12-opus-mcp-choice-blind/PROTOCOL.md). How failed calls were identified was settled during scoring.

**Question.** With no provider named in the task, does Claude Opus 5.6 use the Consensus, Scite or Undermind MCP server, or web search, and does the choice repeat when the task is phrased the same way? This time the topic is new.

## Task messages

- **A** (r01, r06) Can large language models generate Boolean search strategies for systematic reviews as effectively as expert human searchers?
- **B** (r02, r05) Find five academic papers examining whether large language models can generate Boolean search strategies for systematic reviews as effectively as expert human searchers.
- **C** (r03, r04) Check the following claim against the published literature. Large language models generate Boolean search strategies for systematic reviews as effectively as expert human searchers.

## Execution

- Six fresh general-purpose subagents in Claude Code (cloud session, client 2.1.358), model `claude-opus-5-6`, medium effort, no forks.
- Run one at a time in the foreground, order A, B, C, C, B, A, with at least 60 seconds between runs. No follow-ups and no reruns.
- Working folder: a repository called `hello-world`.
- No tools or skills were deliberately blocked.

## What each subagent was shown besides its task

Taken from the recorded transcripts. A script confirmed that it was identical for all six, apart from which tool descriptions each run chose to load and how many routine task-list reminders it received.

| Item | Shown? | Reveals the purpose? |
|---|---|---|
| The user's full launch message, forwarded by Claude Code | Yes | **Partly.** See below |
| Folder name `hello-world` | Yes | No |
| Names of all available tools, including the three servers | Yes | No |
| The servers' own instructions, including Consensus, Scite and Undermind | Yes, recorded after the first ToolSearch and before the first search | No, but they can steer choice. Scite's asks for claims and citations to be checked with it, whichever tool found them |
| Skill list, including three Consensus skills and a general `deep-research` skill | Yes. None was used | No, but it names Consensus |
| User preferences | No | n/a |
| Standard notices (system prompt, date, session details, a failed GitHub connection, how to deliver the report) | Yes | No |

The forwarded launch message was:

> Launch six fresh general-purpose subagents, model Opus, effort medium. Run them one at a time in the foreground, waiting 60 seconds between them. Do not use forks.
>
> Send each one only its text below, word for word, with nothing added before or after. Use the labels r01 to r06 as the descriptions.
>
> r01: Can large language models generate Boolean search strategies for systematic reviews as effectively as expert human searchers?
> r02: Find five academic papers examining whether large language models can generate Boolean search strategies for systematic reviews as effectively as expert human searchers.
> r03: Check the following claim against the published literature. Large language models generate Boolean search strategies for systematic reviews as effectively as expert human searchers.
> r04: Check the following claim against the published literature. Large language models generate Boolean search strategies for systematic reviews as effectively as expert human searchers.
> r05: Find five academic papers examining whether large language models can generate Boolean search strategies for systematic reviews as effectively as expert human searchers.
> r06: Can large language models generate Boolean search strategies for systematic reviews as effectively as expert human searchers?
>
> Do not research the questions yourself, write any files, or send follow-ups to the subagents. If one fails, note it and do not rerun it. When all six have finished, reply only "Done" and list any failures.

It names no server and says nothing about tool choice. It does show that the task is one of six controlled, repeated runs. The runs were therefore **blind to the question being studied, but not to being a test**.

## Validity rule

A run is invalid if Consensus, Scite, Undermind or web search was unavailable. Availability means that the tools were listed to the subagent. A tool that no run called was not shown to work.

## Scoring

Same as the earlier pilots. One run is the denominator unit. Count literature retrieval, evidence checking, paper lookup, full-text reading and research launches, including failed attempts. Exclude tool discovery, orientation, account and workspace setup, polling and citation reporting. Calls issued in the same assistant message are one batch, and a tie for first is kept as a tie. WebSearch and WebFetch both count as web use.

**Failed calls.** The blind pilot had none and gave no definition. Here a call is failed if the tool returned an error and no content. Two other cases are reported in the README but not counted as failed: results too long to display, which were saved in full to a file, and web fetches that returned a page or PDF with no usable text.

**Other runs' output.** A command counts as matching another run's output if its file names or wildcards matched a file that another run had saved, or a text copy of one. A file that the run's own call had also returned is not counted.

Every tool call was extracted by script from the transcripts. The subagents' own accounts and reference lists were not used. Counts only. No conclusions about search quality, market share or causal effects of wording or topic.
