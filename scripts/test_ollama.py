from ollama import generate

response = generate(
    model="qwen2.5:0.5b",
    prompt="Reply with exactly: hello from ollama"
)

print(response.response)

print("\n--- Metrics ---")
print("Prompt tokens:", response.prompt_eval_count)
print("Output tokens:", response.eval_count)
print("Total tokens:", response.prompt_eval_count + response.eval_count)

print("Total duration:", response.total_duration / 1e9, "seconds")
print("Prompt evaluation:", response.prompt_eval_duration / 1e9, "seconds")
print("Generation duration:", response.eval_duration / 1e9, "seconds")
print("Model load duration:", response.load_duration / 1e9, "seconds")