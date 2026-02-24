from traffic_logic import run_cycle

if __name__ == "__main__":
    print("Smart Traffic Management Prototype\n")

    density = {}
    for d in ["N", "S", "E", "W"]:
        val = input(f"Enter density for {d} (0-100): ").strip()
        density[d] = int(val) if val.isdigit() else 0

    result = run_cycle(density)
    print("\nResult:")
    print(result)