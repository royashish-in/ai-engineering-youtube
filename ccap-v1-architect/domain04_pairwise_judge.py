"""CCAP Domain 4 (17%) — Unbiased Pairwise LLM-as-Judge (Position-Swap Check)."""
from dataclasses import dataclass
from typing import Callable


@dataclass
class JudgeResult:
    winner: str  # "first" | "second" | "tie"
    rationale: str


def unbiased_pairwise_judge(
    question: str,
    ans_a: str,
    ans_b: str,
    run_rubric_judge: Callable[[str, str, str], JudgeResult],
) -> str:
    # Score both orderings to detect & neutralize position bias
    forward = run_rubric_judge(question, ans_a, ans_b)
    swapped = run_rubric_judge(question, ans_b, ans_a)

    if forward.winner == "first" and swapped.winner == "second":
        return "A"
    if forward.winner == "second" and swapped.winner == "first":
        return "B"
    return "TIE_ESCALATE_HUMAN"  # Inconsistent judge -> flag for human calibration


if __name__ == "__main__":
    # Consistent judge prefers the concise accurate answer regardless of slot
    consistent = lambda q, first, second: JudgeResult("first" if "exact" in first else "second", "rubric match")
    # Position-biased judge always picks slot 1
    biased = lambda q, first, second: JudgeResult("first", "position bias")

    print("Consistent judge result:", unbiased_pairwise_judge("Q", "exact answer", "verbose answer", consistent))
    print("Biased judge result:    ", unbiased_pairwise_judge("Q", "exact answer", "verbose answer", biased))
