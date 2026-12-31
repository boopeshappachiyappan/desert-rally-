# Desert Rally automated regression tests for all 5 levels

def simulate_level1(fork1, fork2):
    fuel = 60 - 5
    fuel -= 20 if fork1 == "sand" else 30
    fuel -= 20 if fork2 == "sand" else 30
    if fuel < 0:
        return {"won": False, "fuel": 0, "score": 0}
    return {"won": True, "fuel": fuel, "score": 200 + fuel * 5}

def simulate_level2(fork1, fork2, rock_contacts):
    fuel = 60 - 5
    fuel -= 20 if fork1 == "sand" else 30
    fuel -= 20 if fork2 == "sand" else 30
    unique_hits = len(set(rock_contacts))
    fuel -= unique_hits * 3
    if fuel < 0:
        return {"won": False, "fuel": 0, "score": 0}
    clean_bonus = 100 if unique_hits == 0 else 0
    return {"won": True, "fuel": fuel, "score": 200 + fuel * 5 + clean_bonus}

def simulate_level3(choices, hit_pad1=False, hit_pad2=False):
    fuel = 52 - 4
    gate2_open = hit_pad1 and choices[0] == "cheap"
    gate3_open = hit_pad2 and choices[1] == "cheap"
    for idx, ch in enumerate(choices):
        if ch == "cheap":
            fuel -= 14
        else:
            if (idx == 1 and gate2_open) or (idx == 2 and gate3_open):
                fuel -= 14
            else:
                fuel -= 20
    return {"won": fuel >= 0, "fuel": fuel, "used": 52 - fuel}

def is_storm(t):
    return (t % 13) >= 8

def quoted_cost_l4(choice, confirm_time, gate_open=False):
    if choice == "cheap":
        return 14
    base = 14 if gate_open else 20
    return base + (3 if is_storm(confirm_time) else 0)

def simulate_level5(choices, hit_pad1=False, hit_pad2=False, decision_time=2.0):
    fuel = 52 - 4
    time = 3.5 + decision_time  # shared travel < 5s + decision time
    gate2_open = hit_pad1 and choices[0] == "cheap"
    gate3_open = hit_pad2 and choices[1] == "cheap"
    for idx, ch in enumerate(choices):
        if ch == "cheap":
            fuel -= 14
            time += 18.0
        else:
            if (idx == 1 and gate2_open) or (idx == 2 and gate3_open):
                fuel -= 14
            else:
                fuel -= 20
            time += 10.0
    if fuel < 0:
        return {"won": False, "reason": "fuel", "fuel": fuel, "time": time}
    if time > 55.0:
        return {"won": False, "reason": "timeout", "fuel": fuel, "time": time}
    return {"won": True, "fuel": fuel, "time": time, "path": choices}

# Regression: Levels 1-4
assert simulate_level1("sand", "sand")["fuel"] == 15
assert not simulate_level1("rock", "rock")["won"]
assert simulate_level2("sand", "sand", [])["score"] == 375
assert simulate_level2("sand", "rock", ["r1", "r1"])["fuel"] == 2
assert simulate_level3(["cheap", "cheap", "cheap"], False, False)["used"] == 46
assert quoted_cost_l4("fast", 7.5) == 20
assert quoted_cost_l4("fast", 9.0) == 23

# Level 5: pad-assisted win, timeout, and fuel loss
l5_win = simulate_level5(["cheap", "fast", "fast"], hit_pad1=True, hit_pad2=False, decision_time=2.0)
assert l5_win["won"] and l5_win["fuel"] == 0 and l5_win["time"] <= 55.0

l5_timeout = simulate_level5(["cheap", "cheap", "cheap"], decision_time=2.0)
assert not l5_timeout["won"] and l5_timeout["reason"] == "timeout"  # 3.5 + 2 + 54 = 59.5 > 55

l5_fuel_loss = simulate_level5(["fast", "fast", "fast"], decision_time=1.0)
assert not l5_fuel_loss["won"] and l5_fuel_loss["reason"] == "fuel"  # 52 - 4 - 60 = -12

print("P20 all 5 levels regression tests passed!")
