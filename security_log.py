"""
Security Audit Log
------------------
Records every blocked or allowed action.
"""
import datetime

def log(action, allowed):
    return {
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "action": action,
        "allowed": allowed
    }
