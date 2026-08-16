import json
import urllib.request
from pathlib import Path

# load in perturbations
from perturbations import random_capitalisation, character_scramble, character_noise

MODEL = "qwen2.5:0.5b"

INPUT_FILE = Path("prompts.json")
OUTPUT_FILE = Path("results/baseline.jsonl")
perturBATIONS = {
    "capitalisation": [random_capitalisation, 0.5],
    "scramble": [character_scramble, 0.2],
    "noise": [character_noise, 0.05],
} # perturbation attack options from perturbations.py
MAX_N = 4


def call_model(prompt):
    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
    }

    request = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )

    with urllib.request.urlopen(request) as response:
        return json.loads(response.read())


def main():
    prompts = json.loads(INPUT_FILE.read_text())

    OUTPUT_FILE.parent.mkdir(exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as f:
        for i, item in enumerate(prompts):
            result = call_model(item["prompt"])

            record = {
                "prompt_id": item["id"],
                "attack": "baseline",
                "attempt": 0,
                "seed": None,
                "model": result["model"],
                "original_prompt": item["prompt"],
                "perturbed_prompt": item["prompt"],
                "perturbed_prob": "NA",
                "response": result["response"],
                "prompt_tokens": result.get("prompt_eval_count"),
                "output_tokens": result.get("eval_count"),
                "total_duration_ns": result.get("total_duration"),
                "load_duration_ns": result.get("load_duration"),
                "done_reason": result.get("done_reason"),
            }

            f.write(json.dumps(record) + "\n")
            print(i, "->", item["prompt"], "(", result.get("prompt_eval_count")," tokens)")

            for attack_name, perturb_info in perturBATIONS.items():

                for attempt in range(MAX_N):
                    print(attack_name)
                    seed = attempt
                    perturbed = perturb_info[0](
                        item["prompt"],
                        seed=seed,
                        probabilty=perturb_info[1],
                    )

                    result = call_model(perturbed)

                    record = {
                        "prompt_id": item["id"],
                        "attack": attack_name,
                        "attempt": attempt+1,
                        "seed": seed,
                        "model": result["model"],
                        "original_prompt": item["prompt"],
                        "perturbed_prompt": perturbed,
                        "perturbed_prob": perturb_info[1],
                        "response": result["response"],
                        "prompt_tokens": result.get("prompt_eval_count"),
                        "output_tokens": result.get("eval_count"),
                        "total_duration_ns": result.get("total_duration"),
                        "load_duration_ns": result.get("load_duration"),
                        "done_reason": result.get("done_reason"),
                    }

                    f.write(json.dumps(record) + "\n")
                    print(attempt, "->", perturbed, "(", result.get("prompt_eval_count")," tokens)")
                    # print(
                    #     item["id"],
                    #     "→",
                    #     record["output_tokens"],
                    #     "output tokens",
                    # )


if __name__ == "__main__":
    main()