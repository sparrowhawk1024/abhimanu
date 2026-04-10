import requests
import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

def analyze_with_dolphin(target_url, context):
    """
    Sends the aggregated loot to Dolphin 3 8B for autonomous reasoning.
    """
    prompt = f"""
    <|im_start|>system
    You are Abhimanyu-AI, a red-team commander. You have been given raw intelligence from a target.
    Analyze the patterns to find 'The Path of Least Resistance'.
    <|im_end|>
    <|im_start|>user
    TARGET: {target_url}
    ROUTES: {context.get('links')}
    SECRETS: {context.get('secrets')}
    RBAC: {context.get('rbac_issues')}
    PORTS: {context.get('infrastructure')}

    TASK:
    1. Identify the most critical vulnerability.
    2. Create a 3-step exploitation chain.
    3. Suggest a 'Loot' exfiltration strategy.
    <|im_end|>
    <|im_start|>assistant
    """

    try:
        response = requests.post(
            f"{OLLAMA_URL}/api/generate",
            json={
                "model": "dolphin3",
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )
        return response.json().get("response", "AI Reasoning Timeout.")
    except Exception as e:
        return f"Neural link failed: {str(e)}"