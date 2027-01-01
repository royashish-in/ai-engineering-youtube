"""Verified KV-cache VRAM & prefill/decode projection math for Episode 1 (XyQvqGXUgE0).

Run:
    python3 verify_kv_math.py
"""
from __future__ import annotations

import numpy as np


def kv_cache_gb(
    layers: int,
    kv_heads: int,
    head_dim: int,
    seq_len: int,
    batch: int = 1,
    bytes_per_elem: int = 2,  # FP16 = 2, FP8 = 1
) -> float:
    """Estimate KV cache VRAM in GiB (leading factor of 2 stores both K and V tensors)."""
    total_bytes = 2 * layers * kv_heads * head_dim * seq_len * batch * bytes_per_elem
    return total_bytes / (1024 ** 3)


def main() -> None:
    rng = np.random.default_rng(42)
    t_len, d_k = 4, 4
    x = rng.normal(0, 1, size=(t_len, d_k))
    scores = (x @ x.T) / np.sqrt(d_k)
    mask = np.triu(np.ones((t_len, t_len), dtype=bool), k=1)
    scores[mask] = -np.inf
    weights = np.exp(scores - scores.max(axis=-1, keepdims=True))
    weights /= weights.sum(axis=-1, keepdims=True)
    print("causal_weights_row3:", np.round(weights[3], 3).tolist())

    # Example: 8B-class model (32 layers, 128 head_dim) — GQA (8 KV heads) vs MHA (32 KV heads)
    for ctx in (4096, 32768, 131072):
        gqa = kv_cache_gb(32, 8, 128, ctx)
        mha = kv_cache_gb(32, 32, 128, ctx)
        print(f"ctx={ctx:6d} | GQA(8kv)={gqa:.2f} GB | MHA(32kv)={mha:.2f} GB | savings={mha / gqa:.1f}x")

    # Concurrent batch example: 8 users @ 32K context (FP16)
    print(f"batch=8, ctx=32768, GQA(8kv) = {kv_cache_gb(32, 8, 128, 32768, batch=8):.2f} GB KV cache")

    # Exact naive decode projection count (generating token 2001..3000 from context 2000..2999)
    prompt, gen = 2000, 1000
    naive_exact = sum(prompt + t for t in range(gen))
    cached = prompt + gen
    print(f"tokens_processed naive_exact={naive_exact:,} | cached={cached:,} | ratio={naive_exact / cached:.2f}x")


if __name__ == "__main__":
    main()
