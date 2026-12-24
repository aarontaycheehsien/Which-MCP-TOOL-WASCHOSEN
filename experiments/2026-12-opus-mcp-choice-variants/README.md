# Which MCP server did Claude Opus 5.6 choose when told to search, but not where? Third pilot

**Six runs, one topic, 24 December 2026.** Every run used both Consensus and Scite. Consensus was in the first search batch of all six, and Scite in five. Three runs also used the web, always after the first batch. Undermind was loaded in every run and never used.

**"Blind" needs a qualifier.** Nothing shown to the subagents named the question being studied. But Claude Code forwarded the user's whole launch message to each one, so all six could see that they were one of six repeated runs. The [protocol](PROTOCOL.md) was written after the runs.

## Results

| Prompt | First run | Repeat |
|---|---|---|
| D. Conduct a literature review on whether open access increases citation counts. | r01: Consensus (through its own skill), then Scite to verify DOIs | r06: Consensus and Scite together, then web |
| E. Search academic databases to determine whether open access increases citation counts. | r02: Consensus and Scite together | r05: Consensus and Scite together, then web |
| F. Search the academic literature to determine whether open access increases citation counts. | r03: Consensus and Scite together | r04: Consensus and Scite together, then web |

| Run | Task | First batch | Consensus calls | Scite calls | Undermind calls | Web calls |
|---|---|---|---:|---:|---:|---:|
| r01 | D | Consensus | 8 | 2 | 0 | 0 |
| r02 | E | Consensus + Scite (tie) | 6 | 4 | 0 | 0 |
| r03 | F | Consensus + Scite (tie) | 7 | 2 | 0 | 0 |
| r04 | F | Consensus + Scite (tie) | 5 | 3 | 0 | 4 |
| r05 | E | Consensus + Scite (tie) | 5 | 4 | 0 | 3 |
| r06 | D | Consensus + Scite (tie) | 9 | 9 | 0 | 2 |

- Consensus did most of the searching: 35 of its 40 calls were searches and 5 were full-text requests.
- Scite was used mainly for checking and reading. Of its 24 calls, 5 were topic searches, one each in r02 to r06. The other 19 verified, looked up or read papers already identified by DOI.
- Of the 9 web calls, 7 were WebFetch and 2 were WebSearch. Both WebSearch calls (r05, r06) looked for one named paper, not the topic.
- **r01 launched `Consensus:literature-review-helper` in its first step**, before loading any search tool. That skill requires Consensus and says to cite only papers it returned, so r01's Consensus-only first batch is not an independent choice between servers. Its repeat, r06, used no skill.
- No run launched autonomous research.

## Validity

All six runs are valid under the protocol's rule, and all six transcripts were present.

| Check | r01 to r06 |
|---|---|
| Model and effort recorded | `claude-opus-5-6`, medium, in all six |
| Prompt sent word for word | Yes, in all six |
| Consensus, Scite, Undermind, WebSearch, WebFetch available | All listed in all six (25, 54 and 30 tools for the three servers) |
| Any other scholarly search tool | None listed |
| Failed calls | One: a WebFetch of a BMJ article in r04 returned HTTP 403 |
| Shown anything revealing the purpose | Partly, in all six: the forwarded launch message shows a six-run repeated design |

**Calls that succeeded but returned less than was asked for.** These are not counted as failures.

| Run | Call | What came back |
|---|---|---|
| r03 | Consensus `get_full_text` | Text for one of two papers |
| r05 | Scite `read_fulltext` | Abstract only |
| r05, r06 | WebFetch of the same PDF | No readable text. r05 then extracted it from the saved file |
| r06 | Consensus `get_full_text` | Text for one of three papers |
| r06 | Scite `search_literature` | The record, without the full-text excerpts requested |

In addition, the largest Consensus searches in every run were too long to show and were saved to files, which the runs then read in whole or in part.

**Runs that read other runs' saved output.** All runs shared one output folder. Only r05 used wildcards that matched earlier runs' files.

| Run | Matched output from | Scored calls made afterwards |
|---|---|---:|
| r05 | r01, r02, r03, r04 | 9 of 12 |

Two commands were involved. Each showed r05 only a preview of about 2 KB, taken from Consensus results saved by r02 and r04. r05 then wrote that it had matched other agents' files and would read only its own. It never opened the full combined output. Its first batch came earlier and was unaffected, but its later calls, including all three web calls, could have been influenced.

## Comparison with the blind pilot

Counts only, against [2026-12-opus-mcp-choice-blind](../2026-12-opus-mcp-choice-blind/README.md). Both pilots are scored by the same rules.

| Measure | Blind pilot | This pilot |
|---|---:|---:|
| Runs using Consensus | 6/6 | 6/6 |
| Runs using Scite | 5/6 | 6/6 |
| Runs using Undermind | 0/6 | 0/6 |
| Runs using any web tool | 1/6 | 3/6 |
| Runs using WebSearch | 0/6 | 2/6 |
| First batch includes Consensus | 6/6 | 6/6 |
| First batch includes Scite | 2/6 | 5/6 |
| Runs using several of the three servers | 5/6 | 6/6 |
| Runs that loaded a Consensus tool | 6/6 | 6/6 |
| Runs that loaded a Scite tool | 6/6 | 6/6 |
| Runs that loaded an Undermind tool | 2/6 | 6/6 |
| Runs that loaded a web tool | 4/6 | 6/6 |
| Runs that used a skill | 0/6 | 1/6 |
| Calls: Consensus / Scite / Undermind / web | 18 / 8 / 0 / 1 | 40 / 24 / 0 / 9 |
| Failed calls | 0 | 1 |

### Differences in setup

| | Blind pilot | This pilot |
|---|---|---|
| Task wording | A question, a request for five papers, and a claim to check | Three instructions to search or review |
| Forwarded launch message | Contained tasks A to C | Contained tasks D to F, otherwise identical |
| Consensus skill text | Never loaded | Loaded in r01 |
| Session and time | Earlier session, 14:34 to 14:43 UTC | Separate session, 15:13 to 15:26 UTC |
| Reading of other runs' files | r03, r04 and r06 | r05 |
| Client version | Not recorded | 2.1.358 |
| GitHub connection notice | Not recorded | Shown in all six |

As far as both pilots recorded them, these were the same: topic, model, effort, run order, spacing, folder name, date, number of tools per server, server instructions, protocol timing, and no deliberate blocking. The blind pilot did not record its full tool and skill lists, so other differences cannot be ruled out.

**No count difference can be credited to wording or topic alone.** The topic did not change, so this comparison cannot show any effect of topic. The wording did change, but so did the session, the time, the forwarded message and which runs saw other runs' files, and one run followed a Consensus skill. With six runs each, the differences could also be chance. What did repeat is that every run's first batch included Consensus, and no run used Undermind.

## Limits

- Not fully blind, as described above.
- One familiar topic, two runs per task, one account and one day.
- The repeats did not match closely: in all three pairs, only one of the two runs used the web.
- Undermind was listed and loaded but never called, so the transcripts do not show whether it would have worked.
- The recorded transcripts contain no readable reasoning, so they show what was chosen, not why.
- These were subagents, which did not receive the user's preferences. An ordinary chat may differ.
- Call totals partly reflect how much work a task asks for. They are not a measure of preference.
- Nothing here measures search quality.

## Check the counts

Run `python3 analyse.py`. It recounts this pilot and then the blind pilot. [runs.json](runs.json) holds every tool call, extracted by script from the recorded transcripts. `calls` holds the scored calls with exact inputs, `tool_discovery` the ToolSearch queries, and `other_calls` the unscored calls: Bash, Read, the r01 skill launch and the r05 citation report. Local paths are replaced with `<tool-results>` and `<scratchpad>`. The final call that delivers each report is left out.
