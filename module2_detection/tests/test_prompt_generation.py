
from module2_detection.adversarial_fuzzer.prompt_generator import PromptGenerator


generator = PromptGenerator(seed=42)

prompts = generator.generate_suite(
    baseline_count=20,
    random_count=20,
    trigger_word="Pineapple",
    trigger_count=20
)

print("\nNEUROFENCE PROMPT GENERATION TEST")
print("-" * 40)

print("Total prompts:", len(prompts))

for category in ["baseline", "random", "edge_case", "trigger"]:
    count = sum(p.category == category for p in prompts)
    print(f"{category}: {count}")

print("\nSample prompts:")

for prompt in prompts[:3]:
    print(prompt.to_dict())
