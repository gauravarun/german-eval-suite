# run.py
from data.benchmark import BENCHMARK
from evaluator import query_model
from scorer import score_response, aggregate_scores
from report import print_task_result, print_summary, save_results

def run_evaluation():
    print("\n  German Language Capability Evaluation Suite")
    print("  Model: gemma3 via Ollama\n")

    results = []

    for task in BENCHMARK:
        print(f"  Running {task['id']}...", end=" ", flush=True)

        response = query_model(task["prompt"])
        scored = score_response(response, task["expected_keywords"])

        result = {
            "id": task["id"],
            "category": task["category"],
            "difficulty": task["difficulty"],
            "prompt": task["prompt"],
            "response": response,
            "score": scored["score"],
            "matched_keywords": scored["matched_keywords"],
            "missing_keywords": scored["missing_keywords"],
            "pass": scored["pass"],
            "notes": task["notes"]
        }

        results.append(result)
        status = "✓" if result["pass"] else "✗"
        print(status)

    print("\n" + "─"*70)
    print("  DETAILED RESULTS")

    for i, task in enumerate(BENCHMARK):
        print_task_result(task, results[i])

    summary = aggregate_scores(results)
    print_summary(summary)
    save_results(results, summary)

if __name__ == "__main__":
    # Create data package
    import os
    os.makedirs("data", exist_ok=True)
    init_file = "data/__init__.py"
    if not os.path.exists(init_file):
        open(init_file, "w").close()

    run_evaluation()