# Desert Rally automated verification tests

def simulate_level1(fork1, fork2):
    fuel = 60
    fuel -= 5  # shared road
    fuel -= 20 if fork1 == "sand" else 30
    fuel -= 20 if fork2 == "sand" else 30
    if fuel < 0:
        return {"won": False, "fuel": 0, "score": 0}
    return {"won": True, "fuel": fuel, "score": 200 + fuel * 5}

res_sand = simulate_level1("sand", "sand")
assert res_sand["won"] and res_sand["fuel"] == 15 and res_sand["score"] == 275
res_rock = simulate_level1("rock", "rock")
assert not res_rock["won"]
print("P03 tests passed!")
