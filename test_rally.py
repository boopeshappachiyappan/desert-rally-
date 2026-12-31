# Desert Rally automated verification tests

def simulate_level1(fork1, fork2):
    fuel = 60
    fuel -= 5  # shared road
    fuel -= 20 if fork1 == "sand" else 30
    fuel -= 20 if fork2 == "sand" else 30
    return fuel

assert simulate_level1("sand", "sand") == 15, "Two sand roads should leave 15 fuel"
assert simulate_level1("rock", "rock") < 0, "Two fast rock roads should exhaust the tank"
print("P02 tests passed!")
