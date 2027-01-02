# pdtgct-vllm-contrib-docs

Reviewer guides for Pete Tanski's contributions to vLLM and vLLM-Omni, published with GitHub Pages.

Index: https://pdtgct.github.io/pdtgct-vllm-contrib-docs/ (`index.html`).

[Contributions ledger](contributions.md): issues, RFCs and pull requests in vllm-project, with the fork branches that wait to be opened.

| Guide | Source |
| --- | --- |
| [Engine-managed persistent state for streaming models](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/persistent-state/): RFC 1 (vllm#65543), RFC 2 (vllm#65545), RFC 3 (vllm-omni#9848) and the speech-to-text fixes | `persistent-state/index.html` |
| [A walkthrough of vllm#74669](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/persistent-state/pr-74669-walkthrough/): the RFC 1 implementation and its hooks (vllm#67583) step by step, with a formal design, diagrams, animations and code | `persistent-state/pr-74669-walkthrough/index.html` |
| [Rust Riva frontend](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/rust-riva-frontend/): a Riva speech frontend in Rust as a compiled extension of vLLM's Rust frontend (vllm#74449, vllm#74422) | `rust-riva-frontend/index.html` |
| [State pool vs state layer](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/persistent-state/state-pool-vs-state-layer/): vllm#67374 compared with pdtgct/vllm#6, and the plugin port onto it | `persistent-state/state-pool-vs-state-layer/index.html` |
| [Streaming-session designs](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/persistent-state/streaming-session-designs/): the state pool, the state layer, vllm#68539 and vllm#53879 side by side | `persistent-state/streaming-session-designs/index.html` |

## Studies

| Study | Source |
| --- | --- |
| [Duplex admission across frontends](https://pdtgct.github.io/pdtgct-vllm-contrib-docs/studies/vllm-omni-11946-duplex-admission/): vllm-omni#11946 compared with vLLM routing and RFC 1 engine-core admission | `studies/vllm-omni-11946-duplex-admission/index.html` |

Add a guide as `<slug>/index.html` and a study as `studies/<slug>/index.html`, and list each in `index.html`.

## Scripts

| Script | Source |
| --- | --- |
| Scheduler trace: runs vLLM's own scheduler with a simulated model and prints what each step computes. It needs no GPU | [`scripts/scheduler_trace.py`](scripts/scheduler_trace.py) |
