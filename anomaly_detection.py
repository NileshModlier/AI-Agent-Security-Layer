"""
Behavioral Anomaly Detection
----------------------------
Detects unusual agent behavior patterns.
"""

def detect(sequence):
    return len(sequence) > 10 and len(set(sequence)) == 1
