# Desert Rally automated verification tests

def simulate_level1(fork1, fork2):
    fuel = 60
    fuel -= 5  # shared road
    fuel -= 20 if fork1 == "sand" else 30
    fuel -= 20 if fork2 == "sand" else 30
    if fuel < 0:
        return {"won": False, "fuel": 0, "score": 0}
    return {"won": True, "fuel": fuel, "score": 200 + fuel * 5}

def simulate_level2(fork1, fork2, rock_contacts):
    fuel = 60 - 5
    fuel -= 20 if fork1 == "sand" else 30
    fuel -= 20 if fork2 == "sand" else 30
    # Each unique rock contact deducts 3 fuel once
    unique_hits = len(set(rock_contacts))
    fuel -= unique_hits * 3
    if fuel < 0:
        return {"won": False, "fuel": 0, "score": 0}
    clean_bonus = 100 if unique_hits == 0 else 0
    return {"won": True, "fuel": fuel, "score": 200 + fuel * 5 + clean_bonus}

# Level 1 tests
res_sand = simulate_level1("sand", "sand")
assert res_sand["won"] and res_sand["fuel"] == 15 and res_sand["score"] == 275
assert not simulate_level1("rock", "rock")["won"]

# Level 2 tests: clean pass, sustained collision (same rock id repeated), mixed route
clean_l2 = simulate_level2("sand", "sand", [])
assert clean_l2["won"] and clean_l2["score"] == 375
sustained_l2 = simulate_level2("sand", "rock", ["r1", "r1", "r1"])
assert sustained_l2["won"] and sustained_l2["fuel"] == 2  # 60 - 5 - 20 - 30 - 3 = 2
mixed_l2 = simulate_level2("rock", "sand", ["r1"])
assert mixed_l2["won"] and mixed_l2["fuel"] == 2
print("P08 tests passed!")
