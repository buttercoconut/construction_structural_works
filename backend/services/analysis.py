# services/analysis.py
import json
from typing import Dict

# Dummy analysis logic – in real life this would call a FEM solver or external API

def analyze_element(element_data: Dict) -> Dict:
    """Perform a simple static load check.
    Returns a dict with safety_factor and status.
    """
    dead = element_data.get("load", {}).get("dead", 0)
    live = element_data.get("load", {}).get("live", 0)
    total_load = dead + live
    # Simplified capacity based on material
    capacity_map = {
        "steel": 250.0,
        "concrete": 150.0,
        "wood": 80.0,
    }
    capacity = capacity_map.get(element_data.get("material", "concrete"), 150.0)
    safety_factor = capacity / total_load if total_load > 0 else float("inf")
    status = "safe" if safety_factor >= 1.5 else "unsafe"
    return {
        "total_load": total_load,
        "capacity": capacity,
        "safety_factor": round(safety_factor, 2),
        "status": status,
    }
