import json
import os
import time
from dotenv import load_dotenv
import openai
import anthropic

# --- Configuration ---
load_dotenv()
client_openai = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
client_anthropic = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

MODELS_TO_TEST = ["gpt-4o", "claude-3-opus-20240229"]
SAMPLES_PER_PROMPT = 3
PROMPTS_FILE = "prompts/experiments.json"
RESULTS_DIR = "results"

def call_llm(model_name, prompt_text):
    """Calls the specified LLM API and returns the response text."""
    try:
        if "gpt" in model_name:
            print(f"  Calling OpenAI API ({model_name})...")
            response = client_openai.chat.completions.create(
                model=model_name,
                messages=[{"role": "user", "content": prompt_text}],
                temperature=0.5, # Some variability but not too much
            )
            return response.choices[0].message.content
        elif "claude" in model_name:
            print(f"  Calling Anthropic API ({model_name})...")
            response = client_anthropic.messages.create(
                model=model_name,
                max_tokens=1024,
                messages=[{"role": "user", "content": prompt_text}],
                temperature=0.5,
            )
            return response.content[0].text
    except Exception as e:
        print(f"  ERROR calling {model_name}: {e}")
        return f"API call failed for {model_name}."

def run_experiments():
    """Reads prompts and runs them against the specified LLMs."""
    print("--- Starting Data Collection ---")
    os.makedirs(RESULTS_DIR, exist_ok=True)
    try:
        with open(PROMPTS_FILE, 'r') as f:
            experiments = json.load(f)
    except FileNotFoundError:
        print(f"Error: Prompts file not found at {PROMPTS_FILE}. Please run experiment_design.py first.")
        return

    for experiment in experiments:
        hypo = experiment['hypothesis']
        print(f"\n--- Running Experiment for {hypo} ---")
        for prompt_name, prompt_text in experiment['prompts'].items():
            for model in MODELS_TO_TEST:
                for i in range(SAMPLES_PER_PROMPT):
                    print(f"Running: {hypo} -> {prompt_name} -> {model} (Sample {i+1}/{SAMPLES_PER_PROMPT})")
                    
                    response_text = call_llm(model, prompt_text)
                    time.sleep(5) # Be respectful of API rate limits
                    
                    result = {
                        "hypothesis": hypo,
                        "prompt_name": prompt_name,
                        "model": model,
                        "sample_num": i + 1,
                        "timestamp": time.strftime('%Y-%m-%d %H:%M:%S'),
                        "prompt_text": prompt_text,
                        "response_text": response_text
                    }
                    
                    filename = f"{hypo}_{prompt_name}_{model}_sample{i+1}.json"
                    output_path = os.path.join(RESULTS_DIR, filename)
                    with open(output_path, 'w') as f:
                        json.dump(result, f, indent=2)
    print("\n--- All experiments complete. Raw data saved to /results directory. ---")

if __name__ == "__main__":
    run_experiments()