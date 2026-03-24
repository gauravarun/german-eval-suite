# report.py
from tabulate import tabulate
from colorama import Fore, Style, init
import json

init(autoreset=True)

def print_task_result(task: dict, result: dict):
    passed = result["pass"]
    color = Fore.GREEN if passed else Fore.RED
    status = "PASS" if passed else "FAIL"

    print(f"\n{'─'*70}")
    print(f"{color}[{status}] {task['id']}  |  {task['category']}  |  difficulty: {task['difficulty']}{Style.RESET_ALL}")
    print(f"  Score     : {result['score']}")
    print(f"  Matched   : {result['matched_keywords']}")
    print(f"  Missing   : {result['missing_keywords']}")
    print(f"  Notes     : {task['notes']}")
    print(f"\n  PROMPT    :\n  {task['prompt'][:200]}...")
    print(f"\n  RESPONSE  :\n  {result['response'][:400]}")


def print_summary(summary: dict):
    print(f"\n{'═'*70}")
    print(f"  OVERALL RESULTS")
    print(f"{'═'*70}")
    print(f"  Mean Score   : {summary['mean_score']}")
    print(f"  Pass Rate    : {summary['pass_rate']*100:.1f}%")
    print(f"  Total Tasks  : {summary['total_tasks']}")

    print(f"\n  CATEGORY BREAKDOWN")
    rows = []
    for cat, stats in summary["category_breakdown"].items():
        rows.append([cat, stats["num_tasks"], f"{stats['avg_score']:.3f}", f"{stats['pass_rate']*100:.0f}%"])
    print(tabulate(rows, headers=["Category", "Tasks", "Avg Score", "Pass Rate"], tablefmt="rounded_outline"))

    print(f"\n  FAILURE MODE ANALYSIS")
    print("  → Tasks with score < 0.5 are candidates for benchmark iteration.")
    print("  → Missing keywords indicate systematic capability gaps.")
    print(f"{'═'*70}\n")


def save_results(results: list[dict], summary: dict, path: str = "results.json"):
    output = {"summary": summary, "results": results}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)
    print(f"  Results saved to {path}")