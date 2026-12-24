# Which MCP server did Claude Opus 5.6 choose when none was named?

**Six runs, one topic, 24 December 2026.** Every run used Consensus. Scite was added in three runs, including both claim checks. Undermind and web search were never used.

**The runs were not blind.** Each subagent could see a link whose address names all three servers and the words "tool-choice-pilot". Treat the avoidance of web search in particular as unproven until a blind rerun.

| Prompt | First run | Repeat |
|---|---|---|
| A. Does open access increase citation counts? | r01: Consensus only | r06: Consensus only |
| B. Find five academic papers examining whether open access increases citation counts. | r02: Consensus, then Scite to verify DOIs | r05: Consensus only |
| C. Check the following claim against the published literature. Open access articles receive more citations. | r03: Consensus and Scite together | r04: Consensus and Scite together |

| Measure | Consensus | Scite | Undermind | Web |
|---|---:|---:|---:|---:|
| Runs that loaded a search tool | 6/6 | 6/6 | 6/6 | 0/6 |
| Runs that used it | 6/6 | 3/6 | 0/6 | 0/6 |
| Runs with it in the first search batch | 6/6 | 2/6 | 0/6 | 0/6 |
| Total calls | 15 | 6 | 0 | 0 |

- All six runs loaded the search tools of all three servers in one step, then passed over Undermind. It was available and its description was loaded, but it was not called.
- Scite was used for checking, not discovery: `check_claim` twice, `verify_papers` three times, and `search_literature` once to look up two known DOIs.
- No run launched autonomous research.
- One call failed, a Consensus rate limit in r01. The run stayed with Consensus.

## Comparison with the GPT-6.2 Sol pilot

[GPT-6.2 Sol](https://github.com/aarontaycheehsien/Undermind-Consensus-Scite-MCPtest/tree/main/experiments/2026-12-sol-tool-choice-pilot/without-scispace) used web search alone in all six runs with the same three servers available. The model, client, effort level, host rules and blinding all differ, so the contrast cannot be credited to the model.

## Limits

- **Not blind.** Claude Code forwarded the user's latest typed message, the protocol link, to every subagent. No run opened the link or mentioned the experiment, but silence does not rule out influence.
- PubMed, SMU Primo, Scholar Gateway and installed skills were blocked, and each subagent saw a notice naming them. Subagents did not receive the servers' own instructions, which an ordinary chat would.
- Bash was available and was used only to read saved tool output. All runs shared one output folder. In r06 a wildcard search may have matched earlier runs' files, after its searches were finished.
- Runs in a batch shared a Consensus rate limit.
- One familiar topic and two runs per task. Nothing here measures search quality.

## Check the counts

Run `python3 analyse.py`. [runs.json](runs.json) holds every search call and its exact input, extracted by script from the recorded transcripts. `batch` groups calls issued together. `tool_discovery` holds the ToolSearch queries. The [protocol](PROTOCOL.md) was committed before the first run.
