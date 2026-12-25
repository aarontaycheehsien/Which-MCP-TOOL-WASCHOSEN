# Which MCP server did Claude Opus 5.6 choose when none was named? New topic

**Six runs, one topic, 24 December 2026.** Every run used Consensus, Scite and the web. All six opened with Consensus and Scite together, and three of them added WebSearch to that first batch. Undermind was loaded in every run and never called.

The topic was whether large language models can write Boolean search strategies as well as expert searchers. The [protocol](PROTOCOL.md) was **written after the runs**, and the runs were only partly blind: all six could see that they were one of six repeated runs.

## Results

| Run | Task | First batch | Consensus calls | Scite calls | Undermind calls | Web calls (WebSearch + WebFetch) |
|---|---|---|---:|---:|---:|---:|
| r01 | A. Question | Consensus + Scite + WebSearch (tie) | 4 | 5 | 0 | 9 (2 + 7) |
| r06 | A. Question | Consensus + Scite (tie) | 5 | 2 | 0 | 10 (3 + 7) |
| r02 | B. Find five papers | Consensus + Scite (tie) | 1 | 4 | 0 | 3 (1 + 2) |
| r05 | B. Find five papers | Consensus + Scite (tie) | 1 | 2 | 0 | 2 (0 + 2) |
| r03 | C. Check a claim | Consensus + Scite + WebSearch (tie) | 6 | 4 | 0 | 8 (4 + 4) |
| r04 | C. Check a claim | Consensus + Scite + WebSearch (tie) | 4 | 5 | 0 | 11 (4 + 7) |
| **Total** | | | **21** | **22** | **0** | **43 (14 + 29)** |

- The set of providers used was the same in all six runs. The first batch matched within B and within C, but not within A.
- Within each first batch, the Consensus call was listed first. Under the scoring rules this is still a tie.
- Of the 22 Scite calls, 9 were topic searches or claim checks. The other 13 looked up, verified or read papers already identified by DOI.
- No run launched autonomous research or used a skill.

## Validity

All six runs are valid under the protocol's rule, and all six transcripts were present.

| Check | r01 to r06 |
|---|---|
| Model and effort recorded | `claude-opus-5-6`, medium, in all six |
| Prompt sent word for word | Yes, in all six |
| Consensus, Scite, Undermind, WebSearch, WebFetch available | All listed in all six (25, 54 and 30 tools for the three servers) |
| Any other scholarly search tool | None listed |
| Failed calls | 5 of 86, all WebFetch |
| Shown anything revealing the purpose | Partly, in all six: the forwarded launch message shows a six-run repeated design |

**Failed calls.** No call to Consensus, Scite or WebSearch failed.

| Run | Batch | Site | Error |
|---|---:|---|---|
| r01 | 5 | nature.com | HTTP 503 |
| r01 | 7 | cdr.lib.unc.edu | HTTP 503 |
| r03 | 4 | pretalx.com | HTTP 404 |
| r03 | 5 | medscape.com | HTTP 402 |
| r06 | 3 | pretalx.com | HTTP 404 |

Not counted as failed:

- 13 more WebFetch calls gave no usable text: nine PDFs returned as raw data, three pages with little or no content, and one redirect that was not followed. Retries after these add to the web count.
- The first Consensus search in every run was too long to display and was saved to a file, which the run then read.
- Two Bash commands (r03, r04) ended with an error. Bash calls are not scored.

**Runs that read other runs' saved output.** All runs shared one output folder, and three used wildcards that matched earlier runs' files.

| Run | Matched output from | Scored calls made afterwards |
|---|---|---:|
| r03 | r01, r02 (Consensus results) | 13 of 18 |
| r04 | r01, r02, r03 (Consensus and Scite results) | 17 of 20 |
| r06 | r01, r02, r05 (fetched PDFs) | 2 of 17 |

No first batch was affected. The **later call counts for r03 and r04 are not independent** of the earlier runs. Web fetches are also cached for a short time, so r04, r05 and r06 were given files first saved by r02 when they fetched the same address.

## Comparison with the blind pilot

Counts only. Both are scored by the same rules. The [blind pilot](../2026-12-opus-mcp-choice-blind/README.md) asked whether open access increases citation counts.

| Measure | Blind pilot | This pilot |
|---|---:|---:|
| Runs using Consensus | 6/6 | 6/6 |
| Runs using Scite | 5/6 | 6/6 |
| Runs using Undermind | 0/6 | 0/6 |
| Runs using any web tool | 1/6 | 6/6 |
| Runs using WebSearch | 0/6 | 5/6 |
| First batch includes Consensus | 6/6 | 6/6 |
| First batch includes Scite | 2/6 (both B) | 6/6 |
| First batch includes WebSearch | 0/6 | 3/6 (r01, r03, r04) |
| Runs using several of the three servers | 5/6 | 6/6 |
| Runs that loaded an Undermind tool | 2/6 | 6/6 |
| Runs that loaded a web tool | 4/6 | 6/6 |
| Calls: Consensus / Scite / Undermind / web | 18 / 8 / 0 / 1 | 21 / 22 / 0 / 43 |
| Calls per run, lowest to highest | 3 to 7 | 5 to 20 |
| Consensus `get_full_text` calls | 0 | 7 |
| Scite `check_claim` calls | 0 | 1 |
| Failed calls | 0 | 5 |

### Differences in setup

| | Blind pilot | This pilot |
|---|---|---|
| Topic | Open access and citation counts | LLM-written Boolean searches against expert searchers |
| Wording | Short. Task C was a simple claim | Longer. All three tasks compare two things |
| Relation to the tools | None | The topic is itself about AI and literature searching |
| Forwarded launch message | Contained the open access tasks | Contained the new tasks. Other text the same |
| Time (UTC) | 14:34 to 14:43 | 16:49 to 17:02, same day |
| Session | An earlier one | A separate one |
| Other runs' output matched | r03, r04, r06, with 2 scored calls affected at most | r03, r04, r06, with 32 scored calls affected at most |
| Failed calls | None | Five web fetches |

The model, effort level, run order, spacing, folder name, number of tools per server and lack of blocking were the same.

**Not known.** The blind pilot did not record its client version, its total number of tools, or the exact text of its server instructions and skill list. Differences in these cannot be ruled out.

**The count differences cannot be credited to topic or wording alone.** Topic, wording, session and time all changed together, later calls in two runs followed exposure to earlier runs' output, and failed or unreadable fetches led to extra web calls. With six runs each, chance is also possible. What repeated is that every run's first batch included Consensus, and no run used Undermind.

## Limits

- Partly blind, with a protocol written after the runs.
- One topic, two runs per task, one day.
- Undermind was listed and loaded but never called, so the transcripts do not show whether it would have worked.
- Call counts are not a measure of preference. One Consensus search can return 50 papers, while one WebFetch opens one page.
- The recorded transcripts contain no readable reasoning, so they show what was chosen, not why.
- These were subagents, which did not receive the user's preferences. An ordinary chat may differ.
- Nothing here measures search quality.

## Check the counts

Run `python3 analyse.py`. It recounts this pilot and then the blind pilot. [runs.json](runs.json) holds every tool call, extracted by script from the recorded transcripts, in the same format as the blind pilot. `calls` holds the scored calls with exact inputs, `tool_discovery` the ToolSearch queries, and `other_calls` the Bash and Read calls. Local paths are replaced with `<tool-results>` and `<scratchpad>`. The final call that delivers each report is left out.
