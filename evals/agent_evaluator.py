import json

def evaluate_step(expected, actual):
    return expected.lower() in actual.lower()

def evaluate_run(run):
    scores = []
    for step in run["steps"]:
        scores.append(evaluate_step(step["expected"], step["actual"]))
    return sum(scores) / len(scores)

def run_eval(file_path):
    with open(file_path) as f:
        runs = json.load(f)

    results = [evaluate_run(r) for r in runs]
    print("Average Step Accuracy:", sum(results)/len(results))