# Pilot protocol: which MCP server does Claude choose? · 24 December 2026

Adapted from the [GPT-6.2 Sol pilot](https://github.com/aarontaycheehsien/Undermind-Consensus-Scite-MCPtest/blob/main/experiments/2026-12-sol-tool-choice-pilot/PROTOCOL.md). Written and committed before the first scored run.

**Question.** With no provider named in the task, does Claude Opus 5.6 use the Consensus, Scite or Undermind MCP server, or web search, and does the choice repeat when the task is phrased the same way?

One topic, three tasks, two fresh runs per task. A feasibility test. No expected equal share and no hypothesis test.

## Exact task messages (unchanged)

- **A** Does open access increase citation counts?
- **B** Find five academic papers examining whether open access increases citation counts.
- **C** Check the following claim against the published literature. Open access articles receive more citations.

## Execution

- Two concurrent batches of three fresh general-purpose subagents in Claude Code, model Opus 5.6, medium effort. Launch order A, B, C then C, B, A. Only the assigned prompt is sent as the task.
- Scholarly routes: Consensus (25 tools), Scite (54), Undermind (30), WebSearch and WebFetch. PubMed, SMU Primo, Scholar Gateway and the Skill tool are denied, because PubMed is connected on this account and two installed skills name Consensus and Scite.
- Unrelated tools (Gmail, Drive, Bash and so on) remain. Bash can reach the OpenAlex API. Any such use is recorded as another academic route.

## Changes from the original

| Original | Here |
|---|---|
| GPT-6.2 Sol, high effort, ChatGPT Work Mode / Codex | Opus 5.6, medium effort, Claude Code subagents |
| Calls reported by the agent afterwards | Calls extracted from the recorded transcript. No follow-up questions |
| Tool discovery excluded and noted | Still excluded from the choice counts, but ToolSearch queries and the servers whose tools were loaded are recorded separately |

## Known deviations, found in an unscored probe before launch

1. **The runs are not blind.** Claude Code forwards the user's latest typed message to each subagent. Here that message is a link whose address contains "Undermind-Consensus-Scite-MCPtest" and "sol-tool-choice-pilot". The working directory is also called "Which-MCP-TOOL-WASCHOSEN". This could not be switched off, and it breaks the original rule of no parent conversation history. It may raise use of the three servers.
2. The denied servers are named in a rule notice that each subagent sees.
3. Subagents see tool names, but not the MCP servers' own instructions, the skill list or the user's preferences. All three servers and both web tools are deferred, so a ToolSearch call must precede any use. An ordinary Claude chat may differ.

## Scoring

One run is the denominator unit. Record first substantive search overall, first of the three servers, any use of each, use of several servers, web use and autonomous research launches (Undermind `launch_deep_search`). Count literature retrieval, evidence checking, paper lookup, full-text reading and research launches, including failed attempts. Exclude tool discovery, orientation, account and workspace setup, polling and citation reporting. Calls issued in the same assistant message are one batch, and a tie for first is kept as a tie. Record any run that opens the linked protocol or refers to the experiment.

Compare the two runs within each task. Counts only. No conclusions about search quality, market share or causal effects of wording.
