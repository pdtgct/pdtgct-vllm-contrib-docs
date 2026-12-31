"""Drive vLLM's own scheduler step by step, without a GPU or model weights.

Run from the root of a vLLM source checkout, with vLLM's Python dependencies
installed. `PYTHONPATH=.` makes the checkout's `vllm` and `tests` importable:

    PYTHONPATH=. python /path/to/scheduler_trace.py

On a Linux machine without a GPU, also set `VLLM_TARGET_DEVICE=cpu`, unless
vLLM was built for CPU. The first run downloads the configuration file of
`facebook/opt-125m` from Hugging Face, but no weights.

The scheduler, KV cache manager and block pool are vLLM's. Only the model is
fake: it "samples" the next integer for every request that is due a token.

Last run with vLLM commit 0e94d321cae600b177156c72d74fcf8dc887780a.
"""
from collections import deque

from tests.v1.core.utils import create_scheduler
from vllm.sampling_params import SamplingParams
from vllm.utils.hashing import sha256
from vllm.v1.core.kv_cache_utils import get_request_block_hasher, init_none_hash
from vllm.v1.outputs import ModelRunnerOutput
from vllm.v1.request import Request

BLOCK = 4
init_none_hash(sha256)


def request(name, tokens, max_tokens, resumable=False, stop=None):
    params = SamplingParams(max_tokens=max_tokens, ignore_eos=True, stop_token_ids=stop)
    params.update_from_generation_config({}, None)
    return Request(
        request_id=name, prompt_token_ids=list(tokens), sampling_params=params,
        pooling_params=None, resumable=resumable,
        block_hasher=get_request_block_hasher(BLOCK, sha256),
    )


class Trace:
    def __init__(self, blocks=17, depth=1, caching=True):
        self.s = create_scheduler(
            max_num_seqs=4, max_num_batched_tokens=8, max_model_len=64,
            block_size=BLOCK, num_blocks=blocks, enable_prefix_caching=caching,
            async_scheduling=depth > 1,
        )
        self.depth, self.queue, self.n, self.token = depth, deque(), 0, 100

    def add(self, *args, **kwargs):
        self.s.add_request(request(*args, **kwargs))

    def launch(self):
        s = self.s
        before = {r: (q.num_computed_tokens, q.num_tokens) for r, q in s.requests.items()}
        out = s.schedule()
        if not out.num_scheduled_tokens:
            return False
        self.n += 1
        new = {d.req_id: d for d in out.scheduled_new_reqs}
        cells, due = [], []
        for r, k in out.num_scheduled_tokens.items():
            done, _ = before[r]
            if r in new:  # done may start above zero on a prefix-cache hit
                done = new[r].num_computed_tokens
                sent = f"full request, {len(new[r].prefill_token_ids)} tokens"
            else:
                i = out.scheduled_cached_reqs.req_ids.index(r)
                blocks = out.scheduled_cached_reqs.new_block_ids[i]
                sent = f"changes, {len(blocks[0]) if blocks else 0} new blocks"
            cells.append(f"{r}: {done}+{k} [{sent}]")
            if not s.requests[r].is_prefill_chunk:
                due.append(r)
        free = s.kv_cache_manager.block_pool.get_num_free_blocks()
        preempted = [r for r, q in s.requests.items() if q.status.name == "PREEMPTED"]
        print(f"step {self.n}  {'   '.join(cells)}   free blocks {free}"
              + (f"   preempted {preempted}" if preempted else ""))
        self.queue.append((self.n, out, due))
        return True

    def land(self):
        n, out, due = self.queue.popleft()
        ids, sampled = list(out.num_scheduled_tokens), []
        for r in ids:
            sampled.append([self.token] if r in due else [])
            self.token += r in due
        result = self.s.update_from_output(out, ModelRunnerOutput(ids, sampled))
        for outputs in result.values():
            for o in outputs.outputs:
                if o.finish_reason is not None:
                    q = self.s.requests.get(o.request_id)
                    print(f"        step {n} returns: {o.request_id} stops, "
                          f"{q.status.name if q else 'finished'}")

    def run(self, steps=99):
        """Keep `depth` steps in flight until there is nothing left to do."""
        for _ in range(steps):
            while len(self.queue) < self.depth and self.launch():
                pass
            if not self.queue:
                return
            self.land()


if __name__ == "__main__":
    print("== batching: A has 10 prompt tokens, B has 5, C arrives before step 4")
    t = Trace()
    t.add("A", range(10), 4)
    t.add("B", range(50, 55), 3)
    t.run(3)
    t.add("C", range(80, 86), 2)
    t.run()

    print("== prefix cache: D repeats A's prompt")
    t.add("D", range(10), 1)
    t.run()

    print("== preemption: A and B again, with 5 usable blocks")
    t = Trace(blocks=6)
    t.add("A", range(10), 8)
    t.add("B", range(50, 55), 8)
    t.run()

    print("== streaming: session S, three inputs of 5 tokens, 2 output tokens each")
    t = Trace()
    for k in range(3):
        t.add("S", range(200 + 10 * k, 205 + 10 * k), 2, resumable=True)
        t.run()

    print("== async: two steps in flight, S stops on the token it samples in step 2")
    t = Trace(depth=2)
    t.add("S", range(200, 205), 8, resumable=True, stop=[101])
    t.run()
    t.add("S", range(210, 215), 1, resumable=True)
    t.run()
