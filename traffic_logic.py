"""
Prototype: Smart Traffic Light Controller (4-way intersection)

Input: traffic density in each direction (0..100)
Output: which direction gets GREEN and for how many seconds
"""

def choose_green(density: dict):
    # Example density: {"N": 20, "S": 10, "E": 50, "W": 5}
    best_dir = max(density, key=density.get)

    # Simple timing rule
    base = 10
    extra = int(min(density[best_dir], 60) * 0.5)  # cap influence
    green_seconds = base + extra

    return best_dir, green_seconds


def run_cycle(density: dict):
    green_dir, green_time = choose_green(density)
    return {
        "density": density,
        "green_direction": green_dir,
        "green_seconds": green_time,
        "note": "Prototype rule: highest density gets green"
    }