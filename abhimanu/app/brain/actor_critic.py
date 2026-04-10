import requests

def generate_attack_strategy(scan_data):
    """
    Using Dolphin 3 8B for advanced security reasoning.
    """
    # Dolphin responds better to direct, expert-level system prompts
    prompt = f"""
    <|im_start|>system
    You are Abhimanyu AI, an expert autonomous penetration tester. 
    Analyze the raw data and think step-by-step about exploit chains.
    <|im_end|>
    <|im_start|>user
    TARGET: {scan_data['target_url']}
    OPEN PORTS: {scan_data['open_ports']}
    ROUTES: {scan_data['links'][:15]}
    SECRETS: {scan_data['categorized_intel']}

    Based on this loot, generate a high-confidence attack strategy. 
    Look for horizontal movement and privilege escalation possibilities.
    <|im_end|>
    <|im_start|>assistant
    """

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "dolphin3", # 🐬 Updated to use Dolphin 3
            "prompt": prompt,
            "stream": False,
            "options": {
                "num_gpu": 1,         # Ensure it stays on your RTX 3050
                "temperature": 0.4    # Keep it focused and tactical
            }
        }
    )
    
    if response.status_code == 200:
        return response.json().get("response", "Analysis Failed.")
    return "AI Brain (Dolphin) is offline."