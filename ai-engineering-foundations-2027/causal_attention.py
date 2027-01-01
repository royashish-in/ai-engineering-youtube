"""Minimal causal self-attention in pure NumPy (Episode 1 — XyQvqGXUgE0)."""
from __future__ import annotations

import numpy as np


def causal_attention(q: np.ndarray, k: np.ndarray, v: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Compute single-head causal self-attention with a numerically stable softmax."""
    d_k = q.shape[-1]
    scores = (q @ k.T) / np.sqrt(d_k)
    mask = np.triu(np.ones(scores.shape, dtype=bool), k=1)
    scores = np.where(mask, -np.inf, scores)
    shifted = scores - np.max(scores, axis=-1, keepdims=True)
    weights = np.exp(shifted) / np.sum(np.exp(shifted), axis=-1, keepdims=True)
    return weights @ v, weights


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    x = rng.normal(0, 1, size=(4, 4))
    out, w = causal_attention(x, x, x)
    print("output_shape:", out.shape)
    print("row_sums:", np.round(w.sum(axis=-1), 4).tolist())
    print("weights_rounded:\n", np.round(w, 3))
