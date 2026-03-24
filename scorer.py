# scorer.py

def score_response(response: str, expected_keywords: list[str]) -> dict:
    """
    Keyword-presence scoring with confidence.
    Returns score (0.0–1.0), matched keywords, and missing keywords.
    """
    response_lower = response.lower()
    matched = [kw for kw in expected_keywords if kw.lower() in response_lower]
    missing = [kw for kw in expected_keywords if kw.lower() not in response_lower]

    score = len(matched) / len(expected_keywords) if expected_keywords else 0.0

    return {
        "score": round(score, 3),
        "matched_keywords": matched,
        "missing_keywords": missing,
        "pass": score >= 0.5   # threshold: at least half expected keywords present
    }


def aggregate_scores(results: list[dict]) -> dict:
    """Compute per-category and overall statistics."""
    from collections import defaultdict

    category_scores = defaultdict(list)
    for r in results:
        category_scores[r["category"]].append(r["score"])

    category_summary = {}
    for cat, scores in category_scores.items():
        avg = sum(scores) / len(scores)
        category_summary[cat] = {
            "avg_score": round(avg, 3),
            "num_tasks": len(scores),
            "pass_rate": round(sum(1 for s in scores if s >= 0.5) / len(scores), 3)
        }

    all_scores = [r["score"] for r in results]
    overall = {
        "mean_score": round(sum(all_scores) / len(all_scores), 3),
        "pass_rate": round(sum(1 for r in results if r["pass"]) / len(results), 3),
        "total_tasks": len(results),
        "category_breakdown": category_summary
    }
    return overall