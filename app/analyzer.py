def analyze_logs(log_text):

    log_text = log_text.lower()

    if "failed login" in log_text:
        return {
            "risk_level": "Medium",
            "summary": "Multiple failed login attempts detected.",
            "recommendation": "Investigate possible brute-force attempts."
        }

    elif "malware" in log_text:
        return {
            "risk_level": "High",
            "summary": "Potential malware activity detected.",
            "recommendation": "Isolate affected systems immediately."
        }

    return {
        "risk_level": "Low",
        "summary": "No major threats detected.",
        "recommendation": "Continue monitoring."
    }