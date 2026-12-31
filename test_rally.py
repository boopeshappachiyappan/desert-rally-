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
    # 52 tank, 4 shared, 14 fallback or 20 fast (14 if gate opened by pad)
    fuel = 52 - 4
    gate2_open = hit_pad1 and choices[0] == "cheap"
    gate3_open = hit_pad2 and choices[1] == "cheap"
    for idx, ch in enumerate(choices):
        if ch == "cheap":
            fuel -= 14
        else:
            if idx == 1 and gate2_open:
                fuel -= 14
            elif idx == 2 and gate3_open:
                fuel -= 14
            else:
                fuel -= 20
    return {"won": fuel >= 0, "fuel": fuel, "used": 52 - fuel}

# Level 1 & 2
assert simulate_level1("sand", "sand")["fuel"] == 15
assert not simulate_level1("rock", "rock")["won"]
assert simulate_level2("sand", "sand", [])["score"] == 375
assert simulate_level2("sand", "rock", ["r1", "r1"])["fuel"] == 2

# Level 3: 46-unit route with all gates closed
r_closed = simulate_level3(["cheap", "cheap", "cheap"], False, False)
assert r_closed["won"] and r_closed["used"] == 46 and r_closed["fuel"] == 6
# Pad-assisted shortcut
r_pads = simulate_level3(["cheap", "fast", "fast"], True, False)
assert r_pads["won"] and r_pads["used"] == 52  # 4 + 14 + 14 + 20 = 52
print("P12 tests passed!")
