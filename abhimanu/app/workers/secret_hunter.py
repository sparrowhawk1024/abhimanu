import re
import requests
from urllib.parse import urljoin

def extract_secrets_from_js(js_urls):
    """
    Scans Playwright-discovered JS bundles for high-value targets.
    Requirement: Client-side inspection for SPA applications.
    """
    patterns = {
        "Cloud_API_Key": r"(?:key|api|token|secret|auth)[-_=:\s]{1,3}[A-Za-z0-9\-_]{20,}",
        "Firebase_Config": r"[a-z0-9.-]+\.firebaseio\.com",
        "Sensitive_Endpoint": r"/(?:api|v1|v2|admin|config|debug|setup|internal)/[a-zA-Z0-9\-_/]+",
        "JWT_Token": r"ey[A-Za-z0-9-_=]+\.ey[A-Za-z0-9-_=]+\.?[A-Za-z0-9-_.+/=]*"
    }
    
    findings = []
    for url in js_urls:
        try:
            # Low-memory streaming request
            response = requests.get(url, timeout=5, stream=True)
            content = response.text
            
            for label, regex in patterns.items():
                matches = re.findall(regex, content, re.IGNORECASE)
                if matches:
                    findings.append({
                        "category": label,
                        "source": url,
                        "data": list(set(matches)) # Unique findings only
                    })
        except Exception:
            continue
            
    return findings