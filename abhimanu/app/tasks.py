import requests
import json
from .celery_app import celery
from .main import SessionLocal, ScanResult

def ask_the_brain(target_url, raw_data):
    """
    Generates a structured Pentest Report using Llama 3.
    This function sends reconnaissance data to your local AI.
    """
    url = "http://localhost:11434/api/generate"
    
    # Advanced prompt designed for detailed security reporting
    prompt = f"""
    SYSTEM: You are the Lead AI Security Engineer at Abhimanyu Core.
    TASK: Generate a professional 'Vulnerability & Recommendation Report' for the target: {target_url}.
    
    RAW SCAN DATA PROVIDED:
    {raw_data}
    
    REPORT STRUCTURE REQUIRED:
    1. THREAT LEVEL: (CRITICAL, HIGH, MEDIUM, or LOW)
    2. EXECUTIVE SUMMARY: A brief overview of the security posture.
    3. TECHNICAL FINDINGS: List specific vulnerabilities found in headers or status codes.
    4. MITIGATION STEPS: 3 immediate actions the developers must take.
    5. SUGGESTED TOOLS: Which tools (e.g., Nmap, Nikto, Burp Suite) should be used for deeper testing?
    
    Maintain a professional, authoritative tone. Use bullet points for readability.
    """

    payload = {
        "model": "dolphin3:8b", 
        "prompt": prompt, 
        "stream": False
    }

    try:
        # Increased timeout to 60s to allow Llama 3 to 'think' on the RTX 3050
        r = requests.post(url, json=payload, timeout=60)
        json_data = r.json()
        if "error" in json_data:
            return f"Brain Error (Ollama): {json_data['error']}"
        return json_data.get("response", "AI failed to generate report logic.")
    except Exception as e:
        return f"Brain Connection Error: {str(e)}"

@celery.task(name="tasks.full_scan_sequence")
def full_scan_sequence(url):
    """
    The main mission logic. Performs recon, consults AI, and saves to DB.
    """
    print(f"[*] INITIATING PENETRATION TEST SEQUENCE: {url}")
    
    # STEP 1: PASSIVE RECONNAISSANCE
    # We fetch headers to look for version disclosure or missing security flags
    try:
        # verify=False is used for demo purposes to avoid SSL certificate errors
        response = requests.get(url, timeout=10, verify=False)
        recon_data = {
            "status_code": response.status_code,
            "headers": dict(response.headers),
            "server": response.headers.get("Server", "Information Hidden")
        }
        raw_recon_string = json.dumps(recon_data, indent=2)
    except Exception as e:
        raw_recon_string = f"Reconnaissance failed. Target unreachable. Error: {str(e)}"

    # STEP 2: ARTIFICIAL INTELLIGENCE ANALYSIS
    print("[*] CONSULTING THE BRAIN (OLLAMA/DOLPHIN3)...")
    final_report = ask_the_brain(url, raw_recon_string)

    # STEP 3: PERSISTENCE (SAVE TO POSTGRES)
    db = SessionLocal()
    try:
        new_result = ScanResult(url=url, summary=final_report)
        db.add(new_result)
        db.commit()
        print(f"[+] MISSION COMPLETE. Report saved for {url}")
    except Exception as e:
        print(f"[-] DATABASE ERROR: {str(e)}")
        db.rollback()
    finally:
        db.close()
    
    return final_report