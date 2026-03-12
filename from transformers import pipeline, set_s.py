from transformers import pipeline, set_seed
from datetime import datetime

# Set reproducibility seed
set_seed(42)

# Load a better model (you can switch to "gpt2" if needed)
model_name = "gpt2-medium"  # Use "gpt2" if CPU is slow
generator = pipeline("text-generation", model=model_name)

# Function to clean and reduce repetition
def clean_output(text, prompt):
    generated = text[len(prompt):].strip()
    lines = generated.split()
    seen = set()
    result = []
    for word in lines:
        if word in seen and len(result) > 10:
            break
        seen.add(word)
        result.append(word)
    return " ".join(result)

# Suggest prompts if user wants help
def get_prompt():
    print("\nYou can enter your own prompt or choose one of these examples:")
    examples = [
        "The future of technology is",
        "Once upon a time in a faraway land,",
        "As I walked through the forest, I noticed",
        "In the next 10 years, humans will",
        "Education in the digital age will"
    ]
    for i, ex in enumerate(examples, 1):
        print(f"  {i}. {ex}")
    
    choice = input("\nEnter a number to use a preset, or type your own prompt: ").strip()
    if choice.isdigit():
        idx = int(choice)
        if 1 <= idx <= len(examples):
            return examples[idx - 1]
    return choice

# Main function
def complete_sentence():
    print("\n===== Auto Sentence Completion with GPT-2 =====\n")

    prompt = get_prompt()
    if not prompt:
        print("⚠️  Prompt cannot be empty.")
        return

    try:
        max_length = int(input("Enter maximum length of generated text (e.g., 50): "))
        num_outputs = int(input("Enter number of completions (e.g., 2 or 3): "))
    except ValueError:
        print("⚠️  Please enter valid numbers.")
        return

    # Show explanation about truncation (for transparency)
    print("\n⚠️ Note on truncation:")
    print("  When using max_length, the model needs to truncate long inputs.")
    print("  To avoid warnings and control behavior, we set truncation=True.\n")

    print("Generating completions...\n")
    results = generator(
        prompt,
        max_length=max_length,
        num_return_sequences=num_outputs,
        do_sample=True,
        temperature=0.9,
        truncation=True  # ✅ This fixes the warning!
    )

    all_completions = []
    for i, result in enumerate(results):
        raw_text = result['generated_text']
        cleaned = clean_output(raw_text, prompt)
        final_text = f"{prompt} {cleaned}"
        print(f"Completion {i+1}:\n{final_text}\n")
        all_completions.append(final_text)

    # Ask user if they want to save it
    save = input("Do you want to save the completions to a file? (yes/no): ").strip().lower()
    if save == "yes":
        filename = f"sentence_completions_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, "w", encoding="utf-8") as f:
            for i, comp in enumerate(all_completions):
                f.write(f"Completion {i+1}:\n{comp}\n\n")
        print(f"✅ Saved to '{filename}'")

# Run it
if __name__ == "__main__":
    complete_sentence()