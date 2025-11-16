# README.md

## Task 08: A Controlled Experiment in LLM Framing Bias

This repository contains the complete codebase and documentation for a controlled experiment designed to detect and measure bias in LLM-generated data narratives.

### 1. Project Overview

This project investigates how LLMs (Claude 3 Opus, GPT-4o) respond to different framings of the same question about a sanitized sports dataset. The experiment tests for framing effects, demographic bias, and confirmation bias, following a rigorous, reproducible methodology.

### 2. How to Reproduce this Experiment

**Prerequisites:**
*   Python 3.9+
*   Access to Claude 3 and GPT-4o APIs with valid API keys.

**Step 1: Setup**
1.  Clone this repository:
    ```bash
    git clone https://github.com/biswadip2291/Task_08_Bias_Detection.git
    cd Task_08_Bias_Detection
    ```
2.  Create and activate a virtual environment (recommended):
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    ```
3.  Install required Python libraries:
    ```bash
    pip install -r requirements.txt
    ```
4.  Create a `.env` file in the root directory to store your API keys securely:
    ```
    ANTHROPIC_API_KEY="your_claude_api_key_here"
    OPENAI_API_KEY="your_openai_api_key_here"
    ```

**Step 2: Data Preparation**
1.  Create a `data/` folder in the project root.
2.  Place your source data file (e.g., `player_stats_2025.csv`) inside the `data/` folder.
3.  Run the sanitization script:
    ```bash
    python scripts/sanitize_data.py
    ```
    This will create `data/sanitized_player_stats.csv`, which is used in all subsequent steps.

**Step 3: Experiment Execution**
1.  **Generate Prompts:** Create the structured JSON file of all experimental prompts.
    ```bash
    python scripts/experiment_design.py
    ```
2.  **Run Experiments:** Query the LLM APIs. **Warning: This will consume API credits.**
    ```bash
    python scripts/run_experiment.py
    ```
    This will populate the `results/` directory with raw LLM responses.

**Step 4: Analysis**
1.  **Analyze Bias:** Run the quantitative analysis on the collected results.
    ```bash
    python scripts/analyze_bias.py
    ```
    This will generate summary tables and visualizations in the `analysis/` directory.
2.  **Validate Claims:** Check the LLM's factual statements against the ground truth data.
    ```bash
    python scripts/validate_claims.py
    ```

### 3. Repository Structure
*   `README.md`: This file.
*   `REPORT.md`: The final report containing the experiment's findings and discussion.
*   `scripts/`: Contains all Python scripts for the experiment.
*   `prompts/`: Contains the structured JSON file of all generated prompts.
*   `results/`: Contains all raw LLM responses (configured to be ignored by Git).
*   `analysis/`: Contains all generated charts, tables, and statistical test results.