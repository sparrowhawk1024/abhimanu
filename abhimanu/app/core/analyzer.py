def analyze_endpoints(links):
    categorized = {
        "high_risk": [],
        "sensitive_info": [],
        "static_pages": []
    }
    
    for link in links:
        link_lower = link.lower()
        if any(word in link_lower for word in ['login', 'admin', 'password', 'config', 'setup']):
            categorized["high_risk"].append(link)
        elif any(word in link_lower for word in ['about', 'contact', 'faq', 'legal']):
            categorized["static_pages"].append(link)
        else:
            categorized["sensitive_info"].append(link)
            
    return categorized