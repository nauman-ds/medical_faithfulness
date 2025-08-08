"""Utility functions for medical documentation faithfulness evaluator."""

import openai
import os
from dotenv import load_dotenv
from config import FAITHFULNESS_PROMPT_TEMPLATE, OPENAI_MODEL, MAX_TOKENS, TEMPERATURE, OUTPUT_FILE


def load_api_key():
    """Load OpenAI API key from environment."""
    load_dotenv()
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key:
        raise ValueError("OPENAI_API_KEY environment variable not set")
    return api_key


def build_faithfulness_prompt(intended_text: str, predicted_text: str) -> str:
    """Build prompt for faithfulness evaluation."""
    return FAITHFULNESS_PROMPT_TEMPLATE.format(
        intended_text=intended_text,
        predicted_text=predicted_text
    )


def read_files(intended_path: str, predicted_path: str):
    """Read files from paths."""
    try:
        with open(intended_path, 'r', encoding='utf-8') as f:
            intended_text = f.read()
        with open(predicted_path, 'r', encoding='utf-8') as f:
            predicted_text = f.read()
        
        return intended_text, predicted_text
    except Exception as e:
        raise Exception(f"Error reading files: {str(e)}")


def call_openai_api(prompt: str, api_key: str) -> str:
    """Call OpenAI API with the given prompt."""
    try:
        client = openai.OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=MAX_TOKENS,
            temperature=TEMPERATURE
        )
        return response.choices[0].message.content
    except Exception as e:
        raise Exception(f"OpenAI API error: {str(e)}")


def save_result(result: str, filename: str = OUTPUT_FILE):
    """Save evaluation result to file."""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(result)
    except Exception as e:
        raise Exception(f"Error saving result: {str(e)}")


def evaluate_faithfulness_flask(intended_path: str, predicted_path: str, api_key: str):
    """Flask version of faithfulness evaluation."""
    try:
        # Read files
        intended_text, predicted_text = read_files(intended_path, predicted_path)
        
        # Build prompt
        prompt = build_faithfulness_prompt(intended_text, predicted_text)
        
        # Call API
        result = call_openai_api(prompt, api_key)
        
        # Save result
        save_result(result)
        
        return result
        
    except Exception as e:
        return f"Error during evaluation: {str(e)}"


# Keep original function for backwards compatibility
def read_uploaded_files(intended_file, predicted_file):
    """Read and validate uploaded files (Gradio version)."""
    if not intended_file or not predicted_file:
        raise ValueError("Please upload both intended and predicted text files.")
    
    try:
        with open(intended_file.name, 'r', encoding='utf-8') as f:
            intended_text = f.read()
        with open(predicted_file.name, 'r', encoding='utf-8') as f:
            predicted_text = f.read()
        
        return intended_text, predicted_text
    except Exception as e:
        raise Exception(f"Error reading files: {str(e)}")


def evaluate_faithfulness(intended_file, predicted_file, api_key):
    """Main evaluation function combining all steps (Gradio version)."""
    try:
        # Read files
        intended_text, predicted_text = read_uploaded_files(intended_file, predicted_file)
        
        # Build prompt
        prompt = build_faithfulness_prompt(intended_text, predicted_text)
        
        # Call API
        result = call_openai_api(prompt, api_key)
        
        # Save result
        save_result(result)
        
        return result
        
    except Exception as e:
        return f"Error during evaluation: {str(e)}"