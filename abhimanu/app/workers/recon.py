import nmap
import subprocess
import json
import os

def run_nmap_recon(target: str):
    """
    Standard Nmap scan to identify live ports and service versions.
    """
    print(f"[*] Layer 2: Starting Nmap service discovery on {target}")
    nm = nmap.PortScanner()
    
    # -sV: Service versioning
    # -T2: Polite timing for stealth (IDS evasion as per Layer 2 brief)
    # -Pn: Treat all hosts as online (bypass ping blocks)
    # --top-ports 100: Faster recon to protect 12GB RAM
    nm.scan(target, arguments='-sV -T2 -Pn --top-ports 100')
    
    findings = []
    for host in nm.all_hosts():
        for proto in nm[host].all_protocols():
            ports = nm[host][proto].keys()
            for port in ports:
                service = nm[host][proto][port]
                findings.append({
                    "target": target,
                    "url": f"{host}:{port}",
                    "method": proto.upper(),
                    "vulnerability_type": "Open Service",
                    "severity": "INFO",
                    "evidence": f"Service: {service['name']} {service['version']}",
                    "tool_source": "Nmap"
                })
    return findings

def run_subdomain_enum(target_domain: str):
    """
    Subdomain enumeration using Subfinder (Passive recon).
    """
    print(f"[*] Layer 2: Starting Subdomain Enumeration on {target_domain}")
    # Subfinder is fast and respects passive-only flags
    cmd = ["subfinder", "-d", target_domain, "-silent"]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        subdomains = result.stdout.splitlines()
        
        findings = []
        for sub in subdomains:
            findings.append({
                "target": target_domain,
                "url": sub,
                "vulnerability_type": "Discovered Subdomain",
                "severity": "INFO",
                "evidence": "Passive DNS Discovery",
                "tool_source": "Subfinder"
            })
        return findings
    except FileNotFoundError:
        print("[!] Error: Subfinder not found in PATH. Skipping subdomain enum.")
        return []

# This function is what Celery calls
def run_recon_layer(target: str):
    # Combine Nmap and Subdomain discovery
    nmap_results = run_nmap_recon(target)
    
    # Only run subdomain enum if it looks like a domain, not an IP
    sub_results = []
    if not any(char.isdigit() for char in target.split('.')[0]):
         sub_results = run_subdomain_enum(target)
    
    return nmap_results + sub_results