# Contributions ledger

Pete Tanski's ([@pdtgct](https://github.com/pdtgct)) issues, RFCs and pull requests in the [vllm-project](https://github.com/vllm-project) organization, with the fork branches that wait to be opened as pull requests.

Live status, with views by RFC, is in the GitHub Project [vLLM contributions](https://github.com/users/pdtgct/projects/1). The Project shows each issue and pull request's current state; the tables below are a dated snapshot.

Last updated 2026-11-27; #67139 updated 2026-12-05; open pull request heads, RFC 2 rows and fork branch tips updated 2026-12-07; every RFC, pull request, issue and fork branch rechecked 2026-12-09; the vllm#69139 rows updated 2026-12-10; "Open questions for vLLM-Omni maintainers" and the vllm#68603 and vllm-omni#10726 rows added 2026-12-11; the vllm-omni#11946 row added 2026-12-11; the vllm#67144 and vllm#67151 rows updated 2026-12-13; the vllm#74077 row added 2026-12-14; the plugin and frontend release rows updated 2026-12-14; plugin `v0.2.0rc2`, input-driven streams (D4) and every pull request row updated later on 2026-12-14; the RFC 1 rows (vllm#65543, vllm#74669, vllm#67583, vllm#67374 and vllm#67375) updated 2026-12-15; the vllm#74669, vllm#67144, vllm#67151, vllm#65549 and vllm-omni#9849 rows rechecked later on 2026-12-15; the walkthrough of vllm#74669 linked 2026-12-15; the `stt-exact-sample-split-20261216` row added 2026-12-16; the vllm#67583 rows updated 2026-12-17 (head `375ee44e8d`, ready for review); the planned work put in order under "Future roadmap" later on 2026-12-16. Status and head commits come from GitHub on the date given; the lists come from `gh search` by author, which can miss items.

`vllm-project/vllm` limits contributors without write access to 6 open pull requests ([contributing guide, "Pull Request Limits and Escalation"](https://github.com/vllm-project/vllm/blob/main/docs/contributing/README.md#pull-request-limits-and-escalation)). As of 2026-12-17 Pete has 8 open there, 1 of them a draft (#74669) and 7 ready for review (#67583 left draft on 2026-12-17; #67139 merged on 2026-12-04, #65546 on 2026-12-07, #74077 opened on 2026-12-13, and #67374 and #67375 closed on 2026-12-15). That is above the limit of 6 non-draft pull requests, so a draft can be marked ready, or a new non-draft pull request opened, only after a ready pull request closes or returns to draft. Drafts do not count against the limit; Pete keeps new changes on fork branches until a slot frees, rather than opening them as drafts. GitHub allowed undrafting at 5 non-draft pull requests and refused it at 8, which fits a limit of 6 on non-draft pull requests.

As of 2026-12-14, the `pre-run-check` CI job has failed on #67294, #67144, #67151, #65549, #70368 and #74077, and none of them has the `ready` label. The Read the Docs build also fails on #67294, #67144 and #67151. On #67294 the CI bot refused Pete's `/ci run` on 2026-12-07: a reviewer with write access must run `/ci run`, approve the pull request or add the `ready` label first.

## Plan (2026-11-27, RFC 1 updated 2026-12-15)

- RFC 1, 2026-12-15: the rebuilt RFC 1 is upstream. The body of vllm#65543 now describes the state layer with input-driven streams (D4), and draft [vllm#74669](https://github.com/vllm-project/vllm/pull/74669) implements it from branch [`rfc1-rebuilt-20261215`](https://github.com/pdtgct/vllm/tree/rfc1-rebuilt-20261215) at `4fa62354cf`, on `main` `1bcea51762`. [A walkthrough](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/persistent-state/pr-74669-walkthrough/) explains it one landing step at a time. Its first commit carries the same patch as #67583 at `f578c30955`, without #67583's review fixes of 2026-12-17; #67583 lands first. In the CPU test files run on one macOS host, every test that passes on a clean `1bcea51762` also passes with this PR. Its GPU tests last passed on an A40 on 2026-12-15 at `0ad903c3e7`, whose product-code changes are identical. #67583 left draft on 2026-12-17. Plugin `v0.2.0rc2` still runs on the earlier branch [`stage2-d4-token-values-20261214`](https://github.com/pdtgct/vllm/tree/stage2-d4-token-values-20261214) at `fab1cba836`.
- RFC 1 history: the Mamba state layer ([pdtgct/vllm#6](https://github.com/pdtgct/vllm/pull/6)) replaced the state pool of #67374 and #67375, which closed on 2026-12-15. An earlier implementation is on [`pstate-impl-20261122`](https://github.com/pdtgct/vllm/tree/pstate-impl-20261122) at `9503e3b878` (tag `pstate-impl-head`); it passed 896 cases on an A40 on 2026-11-26. The token-budget findings are in the [landscape guide](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/persistent-state/landscape/#status).
- #67583, the model hooks, is a hooks-only change on `main` since 2026-12-15 (two commits since 2026-12-17), so it no longer depends on #67374 or #67375. On 2026-12-17 its head moved to `375ee44e8d`, which answers three Codex review findings: the worker calls `prepare_execution_memory` in its runtime memory pool, so sleep mode releases that memory; model-state graphs are captured inside `capture_pool`; and a stand-in test became real engine-start scenarios. The PR is out of draft. An A40 passed 146 tests at `256fa97432`, the same tree; at `f578c30955` the new test file alone gave 4 failed and 1 passed, as expected.
- RFC 3: move forward. vllm-omni#9849 needs only vllm#65549, and neither depends on RFC 1. The state layer replaced the state pool, so RFC 3's section 1 and its migration step 5 need rewording.

## RFCs

| RFC | Title | Opened | Status | Pull requests |
| --- | --- | --- | --- | --- |
| [vllm#65543](https://github.com/vllm-project/vllm/issues/65543) | RFC 1: scheduler-owned persistent state, initially for cache-aware streaming RNN-T ASR | 2026-11-04 | open; body replaced 2026-12-15 | [#67583](https://github.com/vllm-project/vllm/pull/67583), [#74669](https://github.com/vllm-project/vllm/pull/74669); closed [#65544](https://github.com/vllm-project/vllm/pull/65544), [#67374](https://github.com/vllm-project/vllm/pull/67374), [#67375](https://github.com/vllm-project/vllm/pull/67375) |
| [vllm#65545](https://github.com/vllm-project/vllm/issues/65545) | RFC 2: lifecycle hooks for endpoint plugins (readiness, graceful drain and teardown) | 2026-11-04 | open | [#67294](https://github.com/vllm-project/vllm/pull/67294); merged [#65546](https://github.com/vllm-project/vllm/pull/65546) and [#67139](https://github.com/vllm-project/vllm/pull/67139); four fork branches below |
| [vllm-omni#9848](https://github.com/vllm-project/vllm-omni/issues/9848) | RFC 3: vLLM-Omni on Model Runner V2, with stateful streaming models (Nemotron 3.5 ASR) | 2026-11-04 | open | [vllm-omni#9849](https://github.com/vllm-project/vllm-omni/pull/9849), [vllm#65549](https://github.com/vllm-project/vllm/pull/65549) |
| [vllm-omni#5212](https://github.com/vllm-project/vllm-omni/issues/5212) | Engine-managed persistent state for cache-aware streaming ASR | 2026-07-20 | open | Earlier vLLM-Omni RFC; links to vllm#65543, vllm#65545 and vllm-omni#9848 |
| [vllm-omni#5426](https://github.com/vllm-project/vllm-omni/issues/5426) | Lifecycle-aware application plugins for vLLM-Omni serving | 2026-07-26 | open | Earlier vLLM-Omni RFC; links to vllm#65543, vllm#65545 and vllm-omni#9848 |

## Open pull requests

| PR | Title | RFC | Head | State | Next action |
| --- | --- | --- | --- | --- | --- |
| [vllm#74669](https://github.com/vllm-project/vllm/pull/74669) | [Core] Persistent per-request state on the KV cache state layer, with input-driven streams | RFC 1 | `4fa62354cf` | draft, mergeable since the 2026-12-15 rebase | Rerun the GPU tests at this head (they last passed at `0ad903c3e7`, with identical product-code changes); its CPU failures also occur on a clean `main`. Mark ready once fewer than 6 ready pull requests are open; depends on #67583. Opened 2026-12-15 from fork branch `rfc1-rebuilt-20261215` |
| [vllm#67583](https://github.com/vllm-project/vllm/pull/67583) | [Core] Model Runner V2: model-state graphs and lifecycle hooks | RFC 1 | `375ee44e8d` | ready, mergeable | Review fixes of 2026-12-17 answer three Codex findings; an A40 passed 146 tests at `256fa97432`, the same tree. Waits on maintainer review; hooks only since 2026-12-15; lands before #74669 |
| [vllm#67294](https://github.com/vllm-project/vllm/pull/67294) | [Frontend] Add endpoint plugin readiness and coordinated draining | RFC 2 | `ad756a8e48` | ready, mergeable, changes requested (hickeyma, 2026-12-11) | Re-review: the requested changes are fixed at `ad756a8e48` and [answered](https://github.com/vllm-project/vllm/pull/67294#issuecomment-7637555374) on 2026-12-11. CI still needs a `/ci run`, approval or `ready` label from a reviewer with write access (the bot refused Pete's `/ci run` on 2026-12-07) |
| [vllm#67144](https://github.com/vllm-project/vllm/pull/67144) | [Bugfix][Frontend] Fail speech-to-text requests that finish with error or abort | none | `ff91023351` | ready, mergeable, review required | Review |
| [vllm#67151](https://github.com/vllm-project/vllm/pull/67151) | [Frontend] Pass use_beam_search and max_completion_tokens to speech-to-text models | none | `d7d7075cbf` | ready, mergeable (includes #67144 at `ff91023351`), review required | Review |
| [vllm#65549](https://github.com/vllm-project/vllm/pull/65549) | [Core][MRv2] Build ModelState through an overridable runner method | RFC 3 | `23f5d73073` | ready, mergeable (main merged 2026-12-15), review required | Review; no RFC 1 dependency |
| [vllm#70368](https://github.com/vllm-project/vllm/pull/70368) | [Bugfix][Core] Validate multimodal placeholder ranges from engine clients | none | `751117fd50` | ready, mergeable, no review yet | Fixes [vllm#70367](https://github.com/vllm-project/vllm/issues/70367). Review |
| [vllm#74077](https://github.com/vllm-project/vllm/pull/74077) | [Core] Add opt-in per-token token_values to completion outputs | none | `e373d88a48` | ready, mergeable, review required | Review. Adds an opt-in per-token `token_values` field to completion outputs, which streaming speech models use for per-label confidence and frame indices (Riva `WordInfo.confidence` and word times). The pre-commit CI job waits for a maintainer label. Opened 2026-12-13 from fork branch `token-values-20261213` |
| [vllm-omni#9849](https://github.com/vllm-project/vllm-omni/pull/9849) | [Core] Use vLLM's model-state hook in the MRv2 runner | RFC 3 | `1e2087e74e` | ready, mergeable (main merged 2026-12-15), review required | Review; needs only vllm#65549. The review bot's findings were answered on 2026-12-12 |

## Pull requests to be opened

Each branch is on [pdtgct/vllm](https://github.com/pdtgct/vllm) and waits for the count of ready (non-draft) pull requests to fall below the limit.

| Branch | Tip | Change | Tracks |
| --- | --- | --- | --- |
| [`stt-exact-sample-split-20261216`](https://github.com/pdtgct/vllm/tree/stt-exact-sample-split-20261216) | `5ce2395e7f` | [Frontend] Speech-to-text: serve a file to an input-driven model as one stream, split at exact sample counts (`SpeechToTextConfig.stream_chunk_samples`) | RFC 1, after #74669, whose head `4fa62354cf` it is based on; opens only after #74669 merges. Three commits; the first also makes `AsyncLLM` close the input generator of every streaming-input request. CPU tests pass except those that also fail at `4fa62354cf`; no GPU test has run. With #67151 it has one conflict, in an import block. The last commit, which can be dropped, applies when a chunk would take the stream past `max_model_len`: without `stream`, the route answers HTTP 422 and no transcript; with `stream`, it keeps HTTP 200 and sends one error frame with code 422, then `[DONE]` |
| [`fix/resumed-session-slot-20261210`](https://github.com/pdtgct/vllm/tree/fix/resumed-session-slot-20261210) | `445822dd74` | [Bugfix][Core] Count resumed streaming sessions against `max_num_seqs` | Fixes [vllm#69139](https://github.com/vllm-project/vllm/issues/69139); rebased on `main` `22e5fa6134` 2026-12-10 (replaces `fix/streaming-resumed-session-worker-slot` at `0a09c28165`); opens only if the author of [vllm#69316](https://github.com/vllm-project/vllm/pull/69316) declines the changes; the LoRA end-to-end GPU test has not run on the rebased branch |
| [`serve-http-repeated-signal-exit`](https://github.com/pdtgct/vllm/tree/serve-http-repeated-signal-exit) | `5815d88a6c` | [Frontend] Exit the API server on a repeated signal after engine shutdown | RFC 2 |
| [`endpoint-plugin-authenticated-prefixes`](https://github.com/pdtgct/vllm/tree/endpoint-plugin-authenticated-prefixes) | `f57d81500f` | [Frontend] Let endpoint plugins require the API key for their routes | RFC 2 |
| [`endpoint-plugin-drain-abandonment`](https://github.com/pdtgct/vllm/tree/endpoint-plugin-drain-abandonment) | `517135b8d6` | Drain abandonment, with `--endpoint-plugin-drain-timeout` | RFC 2, after #67294 |
| [`endpoint-plugin-exit-tests`](https://github.com/pdtgct/vllm/tree/endpoint-plugin-exit-tests) | `1ae2e88499` | Exit-status tests and docs: a failed plugin startup exits with status 3 | RFC 2 |

## Issues

| Issue | Title | Opened | Status | Fix |
| --- | --- | --- | --- | --- |
| [vllm#69139](https://github.com/vllm-project/vllm/issues/69139) | Scheduler over-admits past `max_num_seqs` when it skips a resumed streaming-input session, and the GPU worker asserts "No free indices" | 2026-11-21 | open | [vllm#69316](https://github.com/vllm-project/vllm/pull/69316) by another author, open as of 2026-12-14. On 2026-12-10 Pete posted a [review of #69316](https://github.com/vllm-project/vllm/pull/69316#pullrequestreview-6279216092) with three failing scheduler cases and [explained on the issue](https://github.com/vllm-project/vllm/issues/69139#issuecomment-7585041042) why the branch differs materially, as upstream's [AGENTS.md](https://github.com/vllm-project/vllm/blob/main/AGENTS.md) asks; next: the #69316 author takes the changes, or Pete opens `fix/resumed-session-slot-20261210` |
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
| [vllm#68603](https://github.com/vllm-project/vllm/pull/68603), [Bugfix] Exclude dropped streaming inputs from the returned prompt | [@bzsuni](https://github.com/bzsuni) | Reviewed on 2026-12-09 and [2026-12-11](https://github.com/vllm-project/vllm/pull/68603#pullrequestreview-6291704920). The author answered on 2026-12-11 at `3e069efb4a`: removed the custom Rust deserializer and extracted `_merge_streaming_prompt()`; the Omni follow-up is in "Open questions" |
| [vllm-omni#10726](https://github.com/vllm-project/vllm-omni/pull/10726), [Core] Support core ModelState in Omni MRv2 AR | [@ProvenceLavanda](https://github.com/ProvenceLavanda) | RFC 3 step 3. Tested on an A40 and requested one change (the EAGLE-3 drafter refusal) on 2026-11-21; the author addressed it on 2026-11-23 |

## Open questions for vLLM-Omni maintainers

Collected 2026-12-11 for the vLLM-Omni meetup. Each row names the item it rests on and what an answer decides. Record each answer here with its link, and remove the row once the answer is acted on.

| Area | Question | Rests on | Asked or planned | Status |
| --- | --- | --- | --- | --- |
| RFC 3 | Who reviews vllm#65549 on the vLLM side? | [vllm#65549](https://github.com/vllm-project/vllm/pull/65549) has been ready since 2026-11-21 with bot reviews only. [vllm-omni#9849](https://github.com/vllm-project/vllm-omni/pull/9849) needs the hook to replace its monkeypatch, but can merge first through its fallback | planned: meetup 2026-12-11 | open |
| RFC 3 | Which merges first, [vllm-omni#10726](https://github.com/vllm-project/vllm-omni/pull/10726) or vllm-omni#9849? | The second to merge adds the capability check to `_build_omni_model_state`. The author addressed Pete's drafter request on [2026-11-23](https://github.com/vllm-project/vllm-omni/pull/10726#issuecomment-7102776268); head `d262958fc17b` | planned: meetup 2026-12-11 | open |
| RFC 3 | May RFC 3's section 1 and migration step 5 be reworded for the state layer? | Both describe the state pool, which the state layer replaced in RFC 1 ([RFC 1 update](https://github.com/vllm-project/vllm/issues/65543#issuecomment-7069320948)) | planned: meetup 2026-12-11 | open |
| Duplex | Should model-owned state, such as PersonaPlex's Stage 0 encoder rows, move into core state groups or stay with each model? | Question 1 of the Slack post of 2026-11-27; [landscape guide, duplex](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/persistent-state/landscape/#duplex) | Slack 2026-11-27 | no reply recorded |
| Duplex | Should an Omni stage size that state by session count or by bytes, and does any stage hold attention KV and fixed-size state in one engine? | Question 2 of the Slack post; [landscape guide, duplex](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/persistent-state/landscape/#duplex) | Slack 2026-11-27 | no reply recorded |
| Duplex | Is the split right: Omni keeps sessions, epochs, barge-in and leases; core keeps state storage, exactly-once state writes and per-request failure? Must a conversation keep its context across barge-in? | Question 3 of the Slack post; the [landscape guide](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/persistent-state/landscape/) | Slack 2026-11-27 | no reply recorded |
| Duplex | How long must a duplex session last? | On the PersonaPlex path in the [landscape guide](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/persistent-state/landscape/#duplex), attention KV grows by at least one position per frame, 45,000 positions an hour at 12.5 frames per second; without retention or a context reset, the request reaches `max_model_len` | Slack 2026-11-27 | no reply recorded |
| Duplex | Would Omni review a pilot PR that declares PersonaPlex's Stage 0 encoder rows as one state group, after the streaming-ASR version lands? | Question 5 of the Slack post; [landscape guide, duplex](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/persistent-state/landscape/#duplex) | Slack 2026-11-27 | no reply recorded |
| Duplex | Where is the unified full-duplex redesign heading, and is `supports_core_kv_lease` still planned? | [vllm-omni#7181](https://github.com/vllm-project/vllm-omni/issues/7181) is open; the closed [vllm-omni#3745](https://github.com/vllm-project/vllm-omni/issues/3745) proposed a session KV lease. At Omni `4ce8e7b`, `DuplexCapabilities` [declares](https://github.com/vllm-project/vllm-omni/blob/4ce8e7b5bb7e819945a17fe731c6989f450e8084/vllm_omni/engine/duplex/config.py#L84-L110) `supports_core_kv_lease=False`, reserved for scheduler-owned KV lifecycle | planned: meetup 2026-12-11 | open |
| Duplex | For vllm-omni#11946 (admission across duplex frontends on one host): should the frontend that accepts the connection open the session on another frontend's replica group, with the engine core deciding admission? | Each frontend owns disjoint groups since [vllm-omni#8913](https://github.com/vllm-project/vllm-omni/pull/8913); `admit_stream` from RFC 1 grants each slot once. Detail in the [study](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/studies/vllm-omni-11946-duplex-admission/) | [comment](https://github.com/vllm-project/vllm-omni/issues/11946#issuecomment-7632014110) 2026-12-11 | open; feedback period ends about 2026-12-17 |
| Streaming input | Who owns the Omni follow-up to vllm#68603? | `MultimodalOutputProcessor._process_mm_only_outputs` sets `is_prefilling = False` itself and never calls `finish_streaming_update`, so a stage without a detokenizer drops streamed chunks from the prompt once Omni runs a vLLM with [vllm#68603](https://github.com/vllm-project/vllm/pull/68603). The no-detokenizer branch of `OmniRequestState._new_request_output` also skips the abort preview ([Pete's review](https://github.com/vllm-project/vllm/pull/68603#pullrequestreview-6291704920), point 3). The author left it as a follow-up on 2026-12-11 | planned: meetup 2026-12-11 | open |
| Streaming input | Should vllm#69316 take the three fixes, or should Pete's branch open? | [vllm#69139](https://github.com/vllm-project/vllm/issues/69139): resumed streaming-input sessions over-admit past `max_num_seqs`, and the worker asserts "No free indices". [Pete's review](https://github.com/vllm-project/vllm/pull/69316#pullrequestreview-6279216092) of [vllm#69316](https://github.com/vllm-project/vllm/pull/69316) shows three failing cases. As of 2026-12-14 its author has not responded to that review; last author comment 2026-11-30, last force-push 2026-12-07 | planned: meetup 2026-12-11 | open |

## Projects

Public repositories that carry or support this work.

| Repository | Role |
| --- | --- |
| [pdtgct/vllm](https://github.com/pdtgct/vllm) | Fork of vLLM; branches for every vLLM pull request above |
| [pdtgct/vllm-omni](https://github.com/pdtgct/vllm-omni) | Fork of vLLM-Omni; branches for vLLM-Omni pull requests |
| [pdtgct/vllm-nemotron-asr-streaming-plugin](https://github.com/pdtgct/vllm-nemotron-asr-streaming-plugin) | Out-of-tree streaming Nemotron ASR plugin for vLLM core, built on RFC 1. Latest tag [`v0.2.0rc2`](https://github.com/pdtgct/vllm-nemotron-asr-streaming-plugin/tree/v0.2.0rc2) (2026-12-14, signed, on `712fcf8a98`; no GitHub release page), paired with frontend `v0.5.0rc1`; it runs on fork branch [`stage2-d4-token-values-20261214`](https://github.com/pdtgct/vllm/tree/stage2-d4-token-values-20261214) at `fab1cba836`, which carries the state layer, input-driven streams (D4) and vllm#74077. The previous pre-release, [`v0.2.0rc1`](https://github.com/pdtgct/vllm-nemotron-asr-streaming-plugin/releases/tag/v0.2.0rc1), ran on `19abffca4f` |
| [pdtgct/vllm-riva-frontend](https://github.com/pdtgct/vllm-riva-frontend) | Riva and Speech NIM compatibility frontend for vLLM core. Latest release [`v0.5.0rc1`](https://github.com/pdtgct/vllm-riva-frontend/releases/tag/v0.5.0rc1) (2026-12-14, pre-release): per-utterance finals, word times and `stop_history` endpointing; also paired with plugin `v0.2.0rc2` |
| [pdtgct/asr-framework-benchmarking](https://github.com/pdtgct/asr-framework-benchmarking) | Benchmarking harness for ASR serving frameworks |
| [pdtgct/pdtgct-vllm-contrib-docs](https://github.com/pdtgct/pdtgct-vllm-contrib-docs) | These reviewer guides and this ledger |

## Refreshing this page

Add a new issue or pull request to the Project, and set its Effort, RFC, Next action and Fork branch fields. Add a pull request that is not yet open as a draft item titled `[To open] ...`, and convert it when the pull request opens. Refresh the tables here when an RFC or effort changes.

## Future roadmap

This section is the one list of planned work and its order for these contributions. Change the order or the state of an item here; other pages link to this list. The Project tracks issues, pull requests and fork branches that wait to be opened, not planned work without a branch.

### Planned work, in order

Items with the same number have no order between them.

| Order | Item | State on 2026-12-16 | Starts when | Shape |
| --- | --- | --- | --- | --- |
| 1 | GPU tests of vllm#74669 at its head | not run at `4fa62354cf`; Pete runs them on a separate GPU machine | now | the GPU selections of the pull request's description, at the head and at each earlier landing step; every test passes and none is skipped |
| 2 | RFC 1 lands: vllm#67583, then vllm#74669 | #67583 is ready since 2026-12-17; #74669 is a draft | the GPU tests pass, and fewer than 6 ready pull requests are open | maintainer review in the landing order of vllm#65543 |
| 3 | File transcription for input-driven models | built and tested on CPU; no GPU run | vllm#74669 merges; it also needs a plugin release that uses the exact-sample split | the pull request opens from [`stt-exact-sample-split-20261216`](https://github.com/pdtgct/vllm/tree/stt-exact-sample-split-20261216), rebased on `main` |
| 3 | Performance of streaming models on the state layer | not started on the code of vllm#74669 | vllm#74669 merges | lower latency at the same number of streams, measured with the [Nemotron plugin](https://github.com/pdtgct/vllm-nemotron-asr-streaming-plugin) |
| 4 | Tensor parallelism above 1 for state models | core refuses it | the performance work is done, and maintainers answer question 3 of [vllm#65543](https://github.com/vllm-project/vllm/issues/65543) | state pages sharded per rank or replicated; in both designs the ranks agree on a failed row before core publishes its output |
| 4 | State streams in the Rust frontend | the Rust frontend serves plain requests of an input-driven model, but no state streams | the performance work is done, and the frontend can send later inputs to a running request, which [vllm#53454](https://github.com/vllm-project/vllm/pull/53454) (open) adds | admit a stream through `admit_stream`, mark each later input as a continuation, and end the stream on `EngineCoreOutput.terminal`, not on a finish reason |

### Standing items

| Item | Trigger | Shape |
| --- | --- | --- |
| New fork branches open as pull requests | the count of ready (non-draft) pull requests falls below the limit | move each row of "Pull requests to be opened" to "Open pull requests", except `fix/resumed-session-slot-20261210` until the vllm#69316 author answers the review, and `stt-exact-sample-split-20261216` until #74669 merges |
| Answers to the open vLLM-Omni questions | a maintainer answers, on GitHub, on Slack or at a meetup | record the answer and its link in the row, then remove the row once the answer is acted on |
