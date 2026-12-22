# Contributions ledger

Pete Tanski's ([@pdtgct](https://github.com/pdtgct)) projects, RFCs, pull requests and issues in the [vllm-project](https://github.com/vllm-project) organization: streaming speech recognition on vLLM, built on engine-managed persistent state (RFC 1), endpoint plugin lifecycle hooks (RFC 2) and vLLM-Omni on Model Runner V2 (RFC 3).

Status as of 2026-12-22. Live status, with views by RFC, is in the GitHub Project [vLLM contributions](https://github.com/users/pdtgct/projects/1). The [change log](#change-log) at the end records when each row changed.

The `vllm-project/vllm` [contributing guide](https://github.com/vllm-project/vllm/blob/main/docs/contributing/README.md#pull-request-limits-and-escalation) caps contributors without write access at 6 open pull requests, through GitHub's pull request limit. Pete has 9 open there, 7 ready and 2 drafts, and 1 open in `vllm-project/vllm-omni`, which the cap does not cover. GitHub has not enforced the cap as the guide states it: it let #74077 open ready with 6 ready already open, and earlier it allowed undrafting at 5 ready and refused it at 8. New changes wait on fork branches until open pull requests close.

## Projects

| Repository | Role |
| --- | --- |
| [pdtgct/vllm-nemotron-asr-streaming-plugin](https://github.com/pdtgct/vllm-nemotron-asr-streaming-plugin) | Out-of-tree streaming Nemotron ASR plugin for vLLM core, built on RFC 1. Latest tag [`v0.2.0rc2`](https://github.com/pdtgct/vllm-nemotron-asr-streaming-plugin/tree/v0.2.0rc2), paired with frontend `v0.5.0rc1`; runs on fork branch [`stage2-d4-token-values-20261214`](https://github.com/pdtgct/vllm/tree/stage2-d4-token-values-20261214) (`fab1cba836`), which carries the state layer, input-driven streams and vllm#74077 |
| [pdtgct/vllm-riva-frontend](https://github.com/pdtgct/vllm-riva-frontend) | Riva and Speech NIM compatibility frontend for vLLM core. Latest release [`v0.5.0rc1`](https://github.com/pdtgct/vllm-riva-frontend/releases/tag/v0.5.0rc1) (pre-release): per-utterance finals, word times and `stop_history` endpointing |
| [pdtgct/asr-framework-benchmarking](https://github.com/pdtgct/asr-framework-benchmarking) | Benchmarking harness for ASR serving frameworks |
| [pdtgct/vllm](https://github.com/pdtgct/vllm) | Fork of vLLM; branches for every vLLM pull request below |
| [pdtgct/vllm-omni](https://github.com/pdtgct/vllm-omni) | Fork of vLLM-Omni; branches for vLLM-Omni pull requests |
| [pdtgct/pdtgct-vllm-contrib-docs](https://github.com/pdtgct/pdtgct-vllm-contrib-docs) | The reviewer guides and this ledger |

## RFCs

| RFC | Title | Opened | Status | Pull requests |
| --- | --- | --- | --- | --- |
| [vllm#65543](https://github.com/vllm-project/vllm/issues/65543) | RFC 1: persistent per-request state on the KV cache state layer, with input-driven streams | 2026-11-04 | open | [#67583](https://github.com/vllm-project/vllm/pull/67583), [#74669](https://github.com/vllm-project/vllm/pull/74669); closed [#65544](https://github.com/vllm-project/vllm/pull/65544), [#67374](https://github.com/vllm-project/vllm/pull/67374), [#67375](https://github.com/vllm-project/vllm/pull/67375) |
| [vllm#65545](https://github.com/vllm-project/vllm/issues/65545) | RFC 2: lifecycle hooks for endpoint plugins (readiness, graceful drain and teardown) | 2026-11-04 | open | [#67294](https://github.com/vllm-project/vllm/pull/67294); merged [#65546](https://github.com/vllm-project/vllm/pull/65546) and [#67139](https://github.com/vllm-project/vllm/pull/67139); four fork branches below |
| [vllm-omni#9848](https://github.com/vllm-project/vllm-omni/issues/9848) | RFC 3: vLLM-Omni on Model Runner V2, with stateful streaming models (Nemotron 3.5 ASR) | 2026-11-04 | open | [vllm-omni#9849](https://github.com/vllm-project/vllm-omni/pull/9849), [vllm#65549](https://github.com/vllm-project/vllm/pull/65549) |
| [vllm-omni#5212](https://github.com/vllm-project/vllm-omni/issues/5212) | Engine-managed persistent state for cache-aware streaming ASR | 2026-07-20 | open | Earlier vLLM-Omni RFC; links to vllm#65543, vllm#65545 and vllm-omni#9848 |
| [vllm-omni#5426](https://github.com/vllm-project/vllm-omni/issues/5426) | Lifecycle-aware application plugins for vLLM-Omni serving | 2026-07-26 | open | Earlier vLLM-Omni RFC; links to vllm#65543, vllm#65545 and vllm-omni#9848 |

## Open pull requests

| PR | Title | RFC | Head | State | Next action |
| --- | --- | --- | --- | --- | --- |
| [vllm#74669](https://github.com/vllm-project/vllm/pull/74669) | [Core] Persistent per-request state on the KV cache state layer, with input-driven streams | RFC 1 | `f414aeea6c` | draft, mergeable | Mark ready once the open pull request count allows; lands after #67583. Rebased onto `main` `f943c94721`; follows #75328's shutdown rejection ([comment](https://github.com/vllm-project/vllm/pull/74669#issuecomment-7873852566)). CPU failures match a clean `main` except the new GPU and network tests; GPU tests passed on an A40 at the previous head `ab3ed008bd`, not rerun |
| [vllm#67583](https://github.com/vllm-project/vllm/pull/67583) | [Core] Model Runner V2: model-state graphs and lifecycle hooks | RFC 1 | `2d922283fa` | ready, mergeable | Maintainer review; lands before #74669. A40: 146 passed at this head |
| [vllm#67294](https://github.com/vllm-project/vllm/pull/67294) | [Frontend] Add endpoint plugin readiness and coordinated draining | RFC 2 | `98e0ec320d` | ready, mergeable, changes requested (hickeyma) | Re-review by hickeyma (requested changes fixed and [answered](https://github.com/vllm-project/vllm/pull/67294#issuecomment-7637555374)); the meaning of `/ready` is still under discussion. CI needs `/ci run`, approval or the `ready` label from a reviewer with write access. The tag `ci-pin/riva-frontend-v0.5.0rc1` on pdtgct/vllm marks `59a263c92b`, which vllm-riva-frontend `v0.5.0rc1` CI pins |
| [vllm#74077](https://github.com/vllm-project/vllm/pull/74077) | [Core] Add opt-in per-token token_values to completion outputs | none | `37cb8a5f6a` | ready, mergeable, review required | Review; the pre-commit CI job waits for a maintainer label. Adds an opt-in per-token `token_values` field to completion outputs, which streaming speech models use for per-label confidence and frame indices (Riva `WordInfo.confidence` and word times) |
| [vllm#67144](https://github.com/vllm-project/vllm/pull/67144) | [Bugfix][Frontend] Fail speech-to-text requests that finish with error or abort | none | `ff91023351` | ready, mergeable, review required | Review |
| [vllm#67151](https://github.com/vllm-project/vllm/pull/67151) | [Frontend] Pass use_beam_search and max_completion_tokens to speech-to-text models | none | `d7d7075cbf` | ready, mergeable (includes #67144 at `ff91023351`), review required | Review |
| [vllm#65549](https://github.com/vllm-project/vllm/pull/65549) | [Core][MRv2] Build ModelState through an overridable runner method | RFC 3 | `23f5d73073` | ready, mergeable, review required | Review; no RFC 1 dependency |
| [vllm#70368](https://github.com/vllm-project/vllm/pull/70368) | [Bugfix][Core] Validate multimodal placeholder ranges from engine clients | none | `751117fd50` | ready, mergeable, no review yet | Fixes [vllm#70367](https://github.com/vllm-project/vllm/issues/70367). Review |
| [vllm#76546](https://github.com/vllm-project/vllm/pull/76546) | [Perf][Core] Decode tensors through NumPy to keep the GIL | none | `56533c4120` | draft, mergeable | Run `vllm bench serve` on a multimodal model with Python 3.13.13 or later, then mark ready. Builds tensors in `MsgpackDecoder._decode_tensor` through NumPy so the engine core's input thread keeps the GIL; overlaps [vllm#71795](https://github.com/vllm-project/vllm/pull/71795), which removes one `view` |
| [vllm-omni#9849](https://github.com/vllm-project/vllm-omni/pull/9849) | [Core] Use vLLM's model-state hook in the MRv2 runner | RFC 3 | `1e2087e74e` | ready, mergeable, review required | Review; needs only vllm#65549 |

## Pull requests to be opened

Each branch is on [pdtgct/vllm](https://github.com/pdtgct/vllm) and waits for the open pull request count to fall below the limit.

| Branch | Tip | Change | Tracks |
| --- | --- | --- | --- |
| [`stt-exact-sample-split-20261216`](https://github.com/pdtgct/vllm/tree/stt-exact-sample-split-20261216) | `5ce2395e7f` | [Frontend] Speech-to-text: serve a file to an input-driven model as one stream, split at exact sample counts (`SpeechToTextConfig.stream_chunk_samples`) | RFC 1, after #74669, whose previous head `4fa62354cf` it is based on; opens only after #74669 merges. Three commits; the first also makes `AsyncLLM` close the input generator of every streaming-input request. CPU tests pass except those that also fail at `4fa62354cf`; no GPU test has run. With #67151 it has one conflict, in an import block. The last commit, which can be dropped, applies when a chunk would take the stream past `max_model_len`: without `stream`, the route answers HTTP 422 and no transcript; with `stream`, it keeps HTTP 200 and sends one error frame with code 422, then `[DONE]` |
| [`serve-http-repeated-signal-exit`](https://github.com/pdtgct/vllm/tree/serve-http-repeated-signal-exit) | `5815d88a6c` | [Frontend] Exit the API server on a repeated signal after engine shutdown | RFC 2 |
| [`endpoint-plugin-authenticated-prefixes`](https://github.com/pdtgct/vllm/tree/endpoint-plugin-authenticated-prefixes) | `f57d81500f` | [Frontend] Let endpoint plugins require the API key for their routes | RFC 2 |
| [`endpoint-plugin-drain-abandonment`](https://github.com/pdtgct/vllm/tree/endpoint-plugin-drain-abandonment) | `517135b8d6` | Drain abandonment, with `--endpoint-plugin-drain-timeout` | RFC 2, after #67294 |
| [`endpoint-plugin-exit-tests`](https://github.com/pdtgct/vllm/tree/endpoint-plugin-exit-tests) | `1ae2e88499` | Exit-status tests and docs: a failed plugin startup exits with status 3 | RFC 2 |

## Issues

| Issue | Title | Opened | Status | Fix |
| --- | --- | --- | --- | --- |
| [vllm#69139](https://github.com/vllm-project/vllm/issues/69139) | Scheduler over-admits past `max_num_seqs` when it skips a resumed streaming-input session, and the GPU worker asserts "No free indices" | 2026-11-21 | open | [vllm#72463](https://github.com/vllm-project/vllm/pull/72463) by another author, which Pete [supports](https://github.com/vllm-project/vllm/pull/72463#issuecomment-7932417508) over [vllm#69316](https://github.com/vllm-project/vllm/pull/69316) and his own unopened branch [`fix/resumed-session-slot-20261210`](https://github.com/pdtgct/vllm/tree/fix/resumed-session-slot-20261210). Next: its author answers Pete's [requested change](https://github.com/vllm-project/vllm/pull/72463#issuecomment-7932417954), which stops a queue rescan, and a maintainer reviews it. When it merges, #74669 drops its own commit for this issue |
| [vllm#70367](https://github.com/vllm-project/vllm/issues/70367) | Engine core accepts a malformed multimodal `PlaceholderRange` from an engine client and fails in the scheduler | 2026-11-27 | open | [vllm#70368](https://github.com/vllm-project/vllm/pull/70368), ready |

## Closed

| Item | Title | Closed | Outcome |
| --- | --- | --- | --- |
| [vllm#65546](https://github.com/vllm-project/vllm/pull/65546) | [Frontend] Add endpoint plugin startup and cleanup hooks | 2026-12-07 | Merged as `33d6db79bc` (head `59900a0212`); approved by hickeyma, DarkLight1337 and khluu |
| [vllm#67139](https://github.com/vllm-project/vllm/pull/67139) | [Bugfix][Frontend] Refuse new /v1/realtime sessions during shutdown. | 2026-12-04 | Merged as `d865a269aa` (head `3f47ac48f1`); approved by hickeyma on 2026-11-30 |
| [vllm#67374](https://github.com/vllm-project/vllm/pull/67374) | [Core] Persistent state: state pool, scheduling and release fence | 2026-12-15 | Closed unmerged; replaced by #74669 |
| [vllm#67375](https://github.com/vllm-project/vllm/pull/67375) | [Core] Persistent state: stream admission and admitted streams in AsyncLLM | 2026-12-15 | Closed unmerged; replaced by #74669 |
| [vllm#65544](https://github.com/vllm-project/vllm/pull/65544) | [Core] Scheduler-owned persistent state for streaming models | 2026-11-14 | Closed unmerged; split into #67374, #67375 and #67583 |

## Discussions on other contributors' work

| Item | Author | Pete's part |
| --- | --- | --- |
| [pdtgct/vllm#6](https://github.com/pdtgct/vllm/pull/6), [WIP][Core] Persistent state as a standard state layer | [@LucasWilkinson](https://github.com/LucasWilkinson) | Ported the streaming ASR plugin onto it and [reported the result](https://github.com/pdtgct/vllm/pull/6#issuecomment-7039667149) |
| [vllm#68603](https://github.com/vllm-project/vllm/pull/68603), [Bugfix] Exclude dropped streaming inputs from the returned prompt | [@bzsuni](https://github.com/bzsuni) | [Reviewed](https://github.com/vllm-project/vllm/pull/68603#pullrequestreview-6291704920); the author made the changes at `3e069efb4a`. The Omni follow-up is in "Open questions" |
| [vllm-omni#10726](https://github.com/vllm-project/vllm-omni/pull/10726), [Core] Support core ModelState in Omni MRv2 AR | [@ProvenceLavanda](https://github.com/ProvenceLavanda) | RFC 3 step 3. [Re-tested on an A40](https://github.com/vllm-project/vllm-omni/pull/10726#issuecomment-7964959902) at `703ca9a7`; the three follow-ups are done, and Pete [suggested three non-blocking checks](https://github.com/vllm-project/vllm-omni/pull/10726#issuecomment-7965458589). A code owner's [non-voting review](https://github.com/vllm-project/vllm-omni/pull/10726#pullrequestreview-6467220641) has no blocking finding. It awaits maintainer approval and the `buildkite/vllm-omni` check |

## Open questions for vLLM-Omni maintainers

Collected 2026-12-11 for the vLLM-Omni meetup. Each row names the item it rests on and what an answer decides. Record each answer here with its link, and remove the row once the answer is acted on.

| Area | Question | Rests on | Asked or planned | Status |
| --- | --- | --- | --- | --- |
| RFC 3 | Who reviews vllm#65549 on the vLLM side? | [vllm#65549](https://github.com/vllm-project/vllm/pull/65549) has been ready since 2026-11-21 with bot reviews only. [vllm-omni#9849](https://github.com/vllm-project/vllm-omni/pull/9849) needs the hook to replace its monkeypatch, but can merge first through its fallback | planned: meetup 2026-12-11 | open |
| RFC 3 | Which merges first, [vllm-omni#10726](https://github.com/vllm-project/vllm-omni/pull/10726) or vllm-omni#9849? | The second to merge adds the capability check to `_build_omni_model_state`. The combined tree, with vllm-omni#10726 at `703ca9a7`, passes 991 `tests/worker_v2` cases on an A40 with 4 skips | planned: meetup 2026-12-11 | open |
| RFC 3 | May RFC 3's section 1 and migration step 5 be reworded for the state layer? | Both describe the state pool, which the state layer replaced in RFC 1 ([RFC 1 update](https://github.com/vllm-project/vllm/issues/65543#issuecomment-7069320948)) | planned: meetup 2026-12-11 | open |
| Duplex | Should model-owned state, such as PersonaPlex's Stage 0 encoder rows, move into core state groups or stay with each model? | Question 1 of the Slack post of 2026-11-27; [landscape guide, duplex](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/persistent-state/landscape/#duplex) | Slack 2026-11-27 | no reply recorded |
| Duplex | Should an Omni stage size that state by session count or by bytes, and does any stage hold attention KV and fixed-size state in one engine? | Question 2 of the Slack post; [landscape guide, duplex](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/persistent-state/landscape/#duplex) | Slack 2026-11-27 | no reply recorded |
| Duplex | Is the split right: Omni keeps sessions, epochs, barge-in and leases; core keeps state storage, exactly-once state writes and per-request failure? Must a conversation keep its context across barge-in? | Question 3 of the Slack post; the [landscape guide](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/persistent-state/landscape/) | Slack 2026-11-27 | no reply recorded |
| Duplex | How long must a duplex session last? | On the PersonaPlex path in the [landscape guide](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/persistent-state/landscape/#duplex), attention KV grows by at least one position per frame, 45,000 positions an hour at 12.5 frames per second; without retention or a context reset, the request reaches `max_model_len` | Slack 2026-11-27 | no reply recorded |
| Duplex | Would Omni review a pilot PR that declares PersonaPlex's Stage 0 encoder rows as one state group, after the streaming-ASR version lands? | Question 5 of the Slack post; [landscape guide, duplex](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/persistent-state/landscape/#duplex) | Slack 2026-11-27 | no reply recorded |
| Duplex | Where is the unified full-duplex redesign heading, and is `supports_core_kv_lease` still planned? | [vllm-omni#7181](https://github.com/vllm-project/vllm-omni/issues/7181) is open; the closed [vllm-omni#3745](https://github.com/vllm-project/vllm-omni/issues/3745) proposed a session KV lease. At Omni `4ce8e7b`, `DuplexCapabilities` [declares](https://github.com/vllm-project/vllm-omni/blob/4ce8e7b5bb7e819945a17fe731c6989f450e8084/vllm_omni/engine/duplex/config.py#L84-L110) `supports_core_kv_lease=False`, reserved for scheduler-owned KV lifecycle | planned: meetup 2026-12-11 | open |
| Duplex | For vllm-omni#11946 (admission across duplex frontends on one host): should the frontend that accepts the connection open the session on another frontend's replica group, with the engine core deciding admission? | Each frontend owns disjoint groups since [vllm-omni#8913](https://github.com/vllm-project/vllm-omni/pull/8913); `admit_stream` from RFC 1 grants each slot once. Detail in the [study](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/studies/vllm-omni-11946-duplex-admission/) | [comment](https://github.com/vllm-project/vllm-omni/issues/11946#issuecomment-7632014110) 2026-12-11 | open; feedback period ends about 2026-12-17 |
| Streaming input | Who owns the Omni follow-up to vllm#68603? | `MultimodalOutputProcessor._process_mm_only_outputs` sets `is_prefilling = False` itself and never calls `finish_streaming_update`, so a stage without a detokenizer drops streamed chunks from the prompt once Omni runs a vLLM with [vllm#68603](https://github.com/vllm-project/vllm/pull/68603). The no-detokenizer branch of `OmniRequestState._new_request_output` also skips the abort preview ([Pete's review](https://github.com/vllm-project/vllm/pull/68603#pullrequestreview-6291704920), point 3). The author left it as a follow-up | planned: meetup 2026-12-11 | open |

## Refreshing this page

Add a new issue or pull request to the Project, and set its Effort, RFC, Next action and Fork branch fields. Add a pull request that is not yet open as a draft item titled `[To open] ...`, and convert it when the pull request opens. Refresh the tables here when an RFC or effort changes.

## Future roadmap

This section is the one list of planned work and its order for these contributions. Change the order or the state of an item here; other pages link to this list. The Project tracks issues, pull requests and fork branches that wait to be opened, not planned work without a branch.

### Planned work, in order

Items with the same number have no order between them.

| Order | Item | State (updated 2026-12-18) | Starts when | Shape |
| --- | --- | --- | --- | --- |
| 2 | RFC 1 lands: vllm#67583, then vllm#74669 | #67583 is ready; #74669 is a draft, rebased onto `main` `f943c94721` (`f414aeea6c`); its GPU tests passed on an A40 at the previous head `ab3ed008bd` | the open pull request count allows marking #74669 ready | maintainer review in the landing order of vllm#65543 |
| 3 | File transcription for input-driven models | built and tested on CPU; no GPU run | vllm#74669 merges; it also needs a plugin release that uses the exact-sample split | the pull request opens from [`stt-exact-sample-split-20261216`](https://github.com/pdtgct/vllm/tree/stt-exact-sample-split-20261216), rebased on `main` |
| 3 | Performance of streaming models on the state layer | not started on the code of vllm#74669 | vllm#74669 merges | lower latency at the same number of streams, measured with the [Nemotron plugin](https://github.com/pdtgct/vllm-nemotron-asr-streaming-plugin) |
| 4 | Tensor parallelism above 1 for state models | core refuses it | the performance work is done, and maintainers answer question 3 of [vllm#65543](https://github.com/vllm-project/vllm/issues/65543) | state pages sharded per rank or replicated; in both designs the ranks agree on a failed row before core publishes its output |
| 4 | State streams in the Rust frontend | the Rust frontend serves plain requests of an input-driven model, but no state streams | the performance work is done, and the frontend can send later inputs to a running request, which [vllm#53454](https://github.com/vllm-project/vllm/pull/53454) (open) adds | admit a stream through `admit_stream`, mark each later input as a continuation, and end the stream on `EngineCoreOutput.terminal`, not on a finish reason |

### Standing items

| Item | Trigger | Shape |
| --- | --- | --- |
| New fork branches open as pull requests | the open pull request count falls below the limit | move each row of "Pull requests to be opened" to "Open pull requests", except `stt-exact-sample-split-20261216` until #74669 merges |
| Answers to the open vLLM-Omni questions | a maintainer answers, on GitHub, on Slack or at a meetup | record the answer and its link in the row, then remove the row once the answer is acted on |

## Change log

Status and head commits come from GitHub on the date given; the lists come from `gh search` by author, which can miss items.

- 2026-12-22: the vllm-omni#10726 rows updated: its author finished the three follow-ups of 2026-12-16 (rebase, an explicit drafter-output error, a current test plan) at `703ca9a7`. Pete re-tested it on an A40 with vLLM 0.35.0, alone, with `main` and with vllm-omni#9849, and [replied](https://github.com/vllm-project/vllm-omni/pull/10726#issuecomment-7964959902). A [second comment](https://github.com/vllm-project/vllm-omni/pull/10726#issuecomment-7965458589) suggests three non-blocking capability checks.
- 2026-12-22: the vllm#69139 row updated: Pete supports vllm#72463 (head `9083027ea0`) as the one fix and will not open `fix/resumed-session-slot-20261210` (`445822dd74`), so its row and the open question about it are removed. On CPU, with #72463 merged into `main` `6c283453a5`, the branch's four scheduler tests pass, and 3,000 random runs over-admit in none, against 240 on `main`; no GPU run. Pete asked for one change: with all slots full, `schedule()` rescans the waiting queue on every iteration (2.16 ms against 0.17 ms on `main`, 256 slots, one resumed session; 0.19 ms with the change). vllm#69316's author has not answered the 2026-12-10 review.
- 2026-12-21: vllm#76546 opened as a draft (head `56533c4120` on `main` `0122acd15e`). It comes from the hill-climb finding that the engine core's input thread waits for the GIL in `_decode_tensor` at 256 streaming sessions; a runtime patch with the same change cut mean final p50 at 256 streaming sessions 6 to 8 times on an A40 (exploratory, on our WebSocket client, two rounds). GitHub allowed it to open with 8 already open. Open count 9 (7 ready, 2 drafts).
- 2026-12-19: the vllm#74669 rows updated: rebased onto `main` `f943c94721` (head `f414aeea6c`, mergeable, `needs-rebase` removed). Upstream #75328 merged the shutdown and pause rejections into `_reject_add`; the rebase follows it, so a held state stream keeps taking inputs while core drains and a new state-stream opener gets the retryable `engine_shutting_down` error (Pete chose this). A comment on the pull request tells the author of #75328. CPU failures match a clean `main` except the new GPU and network tests; GPU not rerun.
- 2026-12-19: every RFC, pull request and issue rechecked against GitHub. vllm#74669 now conflicts with `main` `f943c94721` (`vllm/v1/engine/core.py`, `vllm/v1/worker/utils.py`; label `needs-rebase`). The RFC 1 row takes vllm#65543's current title. The pull request limit sentence now quotes the contributing guide (6 open pull requests) and records that GitHub has allowed more. Other rows unchanged: heads match, the ready pull requests are mergeable, #67294 still has changes requested by hickeyma, and no pull request closed since 2026-12-15.
- 2026-12-18: the vllm#67294 and vllm#74077 rows updated: `main` `9d96fcd576` merged into both (heads `98e0ec320d` and `37cb8a5f6a`, fast-forward pushes), both mergeable. #67294 conflicted with #52178 in `launcher.py` and `instrumentator/health.py`; the merge also adapts two plugin tests that ended a drain through the watchdog, which #52178 makes a no-op after shutdown is requested. CPU results match `b92f807db8`; the GPU runs were not repeated because the shutdown deadline code is unchanged. #74077 conflicted with #74549 in `output.rs`, resolved by keeping both aux-frame blocks (`pooling_output`, then `new_token_values`); the PR's other changes against `main` are those of `e373d88a48`. Rust engine-core client tests 199 passed; the GPU tests were not repeated.
- 2026-12-18: the vllm#74669 rows updated: rebuilt on `main` `9500aa3438` and #67583's reviewed head `2d922283fa` (head `ab3ed008bd`), with one warmup fix (warmup block ids are 0 while writes go to the null block). Its GPU tests passed on an A40 at the head and steps 2 and 3; step 1 passed on 2026-12-17 at `2d922283fa`. Pete dropped the separate work-GPU run, so the A40 round is its GPU evidence. Its CPU failures also occur on a clean `main`.
- 2026-12-17: the vllm#67294 row updated: head moved from `ad756a8e48` to `b92f807db8` by a fast-forward push: `main` `9500aa3438` merged (`902f5118d3`), requests abort when the shutdown timeout expires after plugin drains (`d6d8449760`), live plugin-drain test (`5955d67c4d`), absolute abort deadline and a tighter live test (`b92f807db8`). Since #64991, EngineCore counts `--shutdown-timeout` from its own signal, so a plugin drain longer than 5 s let the parent kill it before the abort and `[DONE]`. One shutdown deadline now: the frontend aborts its own unfinished requests at the deadline through the new `EngineClient.abort_all()`, and the engine gets the remaining time plus 5 s. A40 at `b92f807db8`: live test `test_shutdown_plugin_drain.py` 1 passed (abort and `[DONE]` at 12.003 s), `test_endpoint_plugins.py` 96 passed; before the fix both streams ended in an InternalServerError at 17.04 s.
- 2026-12-17: the vllm#67583 rows updated. Its head moved to `375ee44e8d`, which answers three Codex review findings: the worker calls `prepare_execution_memory` in its runtime memory pool, so sleep mode releases that memory; model-state graphs are captured inside `capture_pool`; and a stand-in test became real engine-start scenarios. An A40 passed 146 tests at `256fa97432`, the same tree; at `f578c30955` the new test file alone gave 4 failed and 1 passed, as expected. Later that day the head was rebased onto `main` `9500aa3438` and force-pushed to `2d922283fa` (two signed commits, `be9317bdb4` and `2d922283fa`); the only conflict was in `gpu_worker.py`, against #60843, and both methods were kept. Astra High and Opus approved the rebase. On an A40 the head gives `146 passed` and a clean `9500aa3438` gives `126 passed`, none failed or skipped; on macOS CPU the head and `main` fail the same 3 tests and error on the same 1.
- 2026-12-16: the `stt-exact-sample-split-20261216` row added; #67583 left draft; the planned work put in order under "Future roadmap".
- 2026-12-15: the RFC 1 rows (vllm#65543, vllm#74669, vllm#67583, vllm#67374 and vllm#67375) updated: the body of vllm#65543 replaced; draft vllm#74669 opened from [`rfc1-rebuilt-20261215`](https://github.com/pdtgct/vllm/tree/rfc1-rebuilt-20261215), with [a walkthrough](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/persistent-state/pr-74669-walkthrough/); #67583 became hooks-only on `main`; #67374 and #67375 closed. The vllm#74669, vllm#67144, vllm#67151, vllm#65549 and vllm-omni#9849 rows rechecked later that day; `main` merged into vllm#65549 and vllm-omni#9849.
- 2026-12-14: the vllm#74077 row added (opened 2026-12-13 from fork branch `token-values-20261213`); the plugin and frontend release rows updated (plugin `v0.2.0rc2` on `712fcf8a98`, signed, no GitHub release page; the previous pre-release [`v0.2.0rc1`](https://github.com/pdtgct/vllm-nemotron-asr-streaming-plugin/releases/tag/v0.2.0rc1) ran on `19abffca4f`); input-driven streams (D4) and every pull request row updated. As of that day the `pre-run-check` CI job had failed on #67294, #67144, #67151, #65549, #70368 and #74077, none of them with the `ready` label, and the Read the Docs build failed on #67294, #67144 and #67151.
- 2026-12-14: vllm#69316's author had not responded to Pete's review (last author comment 2026-11-30, last force-push 2026-12-07).
- 2026-12-13: the vllm#67144 and vllm#67151 rows updated.
- 2026-12-12: the review bot's findings on vllm-omni#9849 answered.
- 2026-12-11: "Open questions for vLLM-Omni maintainers" and the vllm#68603, vllm-omni#10726 and vllm-omni#11946 rows added. hickeyma requested changes on vllm#67294; Pete fixed them and answered the same day. Pete reviewed vllm#68603 again (first review 2026-12-09); its author answered at `3e069efb4a`, removing the custom Rust deserializer and extracting `_merge_streaming_prompt()`, and left the Omni prefill change as a follow-up.
- 2026-12-10: the vllm#69139 rows updated: Pete posted a [review of #69316](https://github.com/vllm-project/vllm/pull/69316#pullrequestreview-6279216092) with three failing scheduler cases and [explained on the issue](https://github.com/vllm-project/vllm/issues/69139#issuecomment-7585041042) why the branch differs materially, as upstream's [AGENTS.md](https://github.com/vllm-project/vllm/blob/main/AGENTS.md) asks; `fix/resumed-session-slot-20261210` rebased on `main` `22e5fa6134` (replaces `fix/streaming-resumed-session-worker-slot` at `0a09c28165`).
- 2026-12-09: every RFC, pull request, issue and fork branch rechecked.
- 2026-12-07: open pull request heads, RFC 2 rows and fork branch tips updated; vllm#65546 merged; the CI bot refused Pete's `/ci run` on #67294.
- 2026-12-05: the #67139 row updated (merged 2026-12-04).
- 2026-11-27: last full update of the tables; the plan dated.
- 2026-11-23: the vllm-omni#10726 author addressed Pete's drafter request.
- 2026-11-21: Pete tested vllm-omni#10726 on an A40 and requested one change (the EAGLE-3 drafter refusal).

Earlier notes moved from the top of this page on 2026-12-18:

- Pull request limit: GitHub allowed undrafting at 5 non-draft pull requests and refused it at 8, which fits a limit of 6 on non-draft pull requests. Drafts do not count against the limit.
- RFC 1 history: the Mamba state layer ([pdtgct/vllm#6](https://github.com/pdtgct/vllm/pull/6)) replaced the state pool of #67374 and #67375. An earlier implementation is on [`pstate-impl-20261122`](https://github.com/pdtgct/vllm/tree/pstate-impl-20261122) at `9503e3b878` (tag `pstate-impl-head`); it passed 896 cases on an A40 on 2026-11-26. The token-budget findings are in the [landscape guide](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/persistent-state/landscape/#status).
- RFC 3: vllm-omni#9849 needs only vllm#65549, and neither depends on RFC 1. The state layer replaced the state pool, so RFC 3's section 1 and its migration step 5 need rewording.
