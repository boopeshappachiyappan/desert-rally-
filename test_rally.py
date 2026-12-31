# Desert Rally automated verification tests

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

# Level 1-3
assert simulate_level1("sand", "sand")["fuel"] == 15
assert not simulate_level1("rock", "rock")["won"]
assert simulate_level2("sand", "sand", [])["score"] == 375
assert simulate_level2("sand", "rock", ["r1", "r1"])["fuel"] == 2
assert simulate_level3(["cheap", "cheap", "cheap"], False, False)["used"] == 46
assert simulate_level3(["cheap", "fast", "fast"], True, False)["used"] == 52

# Level 4: same branch before storm (t=7.5) vs during storm (t=9.0); confirmed cost locked
assert quoted_cost_l4("fast", 7.5) == 20
assert quoted_cost_l4("fast", 9.0) == 23
print("P16 tests passed!")
