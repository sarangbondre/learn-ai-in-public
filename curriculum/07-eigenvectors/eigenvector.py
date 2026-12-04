# Eigenvectors and eigenvalues: where does a truck fleet settle, and how fast does it recover?
# 100 trucks move between 4 hubs every day. Only NumPy.
import numpy as np
hubs = ["Pune", "Mumbai", "Nagpur", "Delhi"]
# Column j = where a truck at hub j is the next morning (each column adds up to 1)
M = np.array([
    # from: Pune  Mumbai Nagpur Delhi
    [0.50, 0.30, 0.20, 0.10],   # to Pune
    [0.30, 0.50, 0.10, 0.20],   # to Mumbai
    [0.10, 0.10, 0.60, 0.20],   # to Nagpur
    [0.10, 0.10, 0.10, 0.50],   # to Delhi
])

# 1) Repeat the same day many times, starting with all 100 trucks stuck in Nagpur (a disruption)
fleet = np.array([0, 0, 100.0, 0])
for day in range(1, 31):
    fleet = M @ fleet                      # one day of movement = multiply by the matrix
    if day in (1, 2, 5, 10, 30):
        print(f"day {day:>2}: " + "  ".join(f"{h} {n:5.1f}" for h, n in zip(hubs, fleet)))

# 2) The eigenvector with eigenvalue 1 is the pattern the fleet settles into
values, vectors = np.linalg.eig(M)
order = np.argsort(-np.abs(values))
values, vectors = values[order].real, vectors[:, order].real
settled = 100 * vectors[:, 0] / vectors[:, 0].sum()
print("\neigenvalues:", np.round(values, 3))
print("settled fleet (eigenvector):", "  ".join(f"{h} {n:.1f}" for h, n in zip(hubs, settled)))

# 3) The second-biggest eigenvalue says how fast a disruption fades: it shrinks by that factor every day
def recovery_days(matrix):
    second = sorted(np.abs(np.linalg.eigvals(matrix)))[-2]
    return second, int(np.ceil(np.log(0.01) / np.log(second)))   # days until 99% of the shock is gone
lam, days = recovery_days(M)
print(f"\nsecond eigenvalue {lam:.2f}: about {days} days to recover from a disruption")

# 4) Same network, but Nagpur now holds trucks longer (loading delays)
slow = M.copy()
slow[:, 2] = [0.05, 0.05, 0.85, 0.05]
lam2, days2 = recovery_days(slow)
print(f"Nagpur holds trucks longer: second eigenvalue {lam2:.2f}, about {days2} days to recover")

# 5-MINUTE TWEAK CHALLENGE
# 1. Start the fleet anywhere else, e.g. all in Delhi. Does it settle to the same pattern?
# 2. Make Nagpur hold trucks even longer (0.95). What happens to recovery time?
# 3. Change any numbers in M, keeping each column adding up to 1. Does the biggest eigenvalue ever stop being 1? Why not?
