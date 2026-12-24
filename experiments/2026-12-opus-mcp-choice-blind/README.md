# Which MCP server did Claude Opus 5.6 choose when none was named? Second pilot

**Six runs, one topic, 24 December 2026.** Every run used Consensus, and used it in its first search batch. Scite was added in five runs. Web search was never used, though one run fetched one web page. Undermind was never used.

**"Blind" needs a qualifier.** Nothing shown to the subagents named the question being studied. But Claude Code forwarded the user's whole launch message to each one, so all six could see that they were one of six repeated runs. The [protocol](PROTOCOL.md) was written after the runs.

## Results

| Prompt | First run | Repeat |
|---|---|---|
| A. Does open access increase citation counts? | r01: Consensus, then Scite to verify DOIs | r06: Consensus only |
| B. Find five academic papers examining whether open access increases citation counts. | r02: Consensus and Scite together | r05: Consensus and Scite together |
| C. Check the following claim against the published literature. Open access articles receive more citations. | r03: Consensus, then Scite and one WebFetch | r04: Consensus, then Scite |

| Run | Task | First batch | Consensus calls | Scite calls | Undermind calls | Web calls |
|---|---|---|---:|---:|---:|---:|
| r01 | A | Consensus | 3 | 1 | 0 | 0 |
| r02 | B | Consensus + Scite (tie) | 1 | 2 | 0 | 0 |
| r03 | C | Consensus | 4 | 2 | 0 | 1 |
| r04 | C | Consensus | 4 | 1 | 0 | 0 |
| r05 | B | Consensus + Scite (tie) | 1 | 2 | 0 | 0 |
| r06 | A | Consensus | 5 | 0 | 0 | 0 |

- Scite was used mainly for checking. Of its 8 calls, one was a topic search (r02). The other seven looked up or verified papers already identified by DOI, title or reference.
- The one web call was a WebFetch of a journal correction notice in r03. WebSearch was loaded in four runs and never called.
- No run launched autonomous research, used a skill or had a failed call.

## Validity

All six runs are valid under the protocol's rule, and all six transcripts were present.

| Check | r01 to r06 |
|---|---|
| Model and effort recorded | `claude-opus-5-6`, medium, in all six |
| Prompt sent word for word | Yes, in all six |
| Consensus, Scite, Undermind, WebSearch, WebFetch available | All listed in all six (25, 54 and 30 tools for the three servers) |
| Any other scholarly search tool | None listed |
| Failed calls | None |
| Shown anything revealing the purpose | Partly, in all six: the forwarded launch message shows a six-run repeated design |

**Runs that read other runs' saved output.** All runs shared one output folder, and three used wildcards that matched earlier runs' files.

| Run | Matched output from | Scored calls made afterwards |
|---|---|---:|
| r03 | r01, r02 | 2 (one Scite, and the only WebFetch) |
| r04 | r01, r02, r03 | 0 |
| r06 | r01 to r05 | 0 |

So the first batch was unaffected in every run. Only r03's last batch could have been influenced.

## Comparison with the first pilot

Counts only. Both pilots are scored by the same rules.

| Measure | First pilot | This pilot |
|---|---:|---:|
| Runs using Consensus | 6/6 | 6/6 |
| Runs using Scite | 3/6 | 5/6 |
| Runs using Undermind | 0/6 | 0/6 |
| Runs using any web tool | 0/6 | 1/6 |
| First batch includes Consensus | 6/6 | 6/6 |
| First batch includes Scite | 2/6 (both C) | 2/6 (both B) |
| Runs using several of the three servers | 3/6 | 5/6 |
| Runs that loaded a Consensus tool | 6/6 | 6/6 |
| Runs that loaded a Scite tool | 6/6 | 6/6 |
| Runs that loaded an Undermind tool | 6/6 | 2/6 |
| Runs that loaded a web tool | 0/6 | 4/6 |
| Calls: Consensus / Scite / Undermind / web | 15 / 6 / 0 / 0 | 18 / 8 / 0 / 1 |
| Scite `check_claim` calls | 2 | 0 |
| Failed calls | 1 | 0 |

### Differences in setup

| | First pilot | This pilot |
|---|---|---|
| Forwarded message | A link naming all three servers and "tool-choice-pilot" | The six-run launch message, naming no server |
| Folder name | Named the tool-choice question | `hello-world` |
| Timing | Two concurrent batches of three | One at a time, at least 60 seconds apart |
| Consensus rate limit | Shared within a batch, one call failed | No overlap, no failures |
| Server instructions | Not shown | Shown, including Scite's request to verify all citations |
| Skills | Blocked, and not listed | Listed and allowed, none used |
| PubMed, SMU Primo, Scholar Gateway | Denied, and named in a notice | Not listed, and no notice |
| Unrelated tools | Included Gmail, among others | A different set, without Gmail |
| Protocol | Committed before the runs | Written after the runs |

The model, effort level, task wording, run order, date and number of tools per server were the same. The client version for the first pilot was not recorded, so it cannot be compared.

**These differences changed together, so none of the count differences can be credited to blinding alone.** Scite's own instructions, for example, could account for its wider use. With six runs each, the differences could also be chance. What did repeat is that every run started with Consensus, and none used Undermind or WebSearch.

## Limits

- Not fully blind, as described above.
- One familiar topic, two runs per task, one account and one day.
- Undermind and WebSearch were listed but never called, so the transcripts do not show whether they would have worked.
- The recorded transcripts contain no readable reasoning, so they show what was chosen, not why.
- These were subagents, which did not receive the user's preferences. An ordinary chat may differ.
- Nothing here measures search quality.

## Check the counts

Run `python3 analyse.py`. It recounts this pilot and then the first. [runs.json](runs.json) holds every tool call, extracted by script from the recorded transcripts. `calls` holds the scored calls with exact inputs, `tool_discovery` the ToolSearch queries, and `other_calls` the Bash calls. Local paths are replaced with `<tool-results>` and `<scratchpad>`. The final call that delivers each report is left out.
