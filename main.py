
from statistics import mean, stdev

from network_graph import VERTICES, EDGES, TERMINALS
from connectivity import is_network_up
from monte_carlo import estimate_reliability
from destruction_spectrum import (
    estimate_destruction_spectrum,
    reliability_from_spectrum,
)


# ============================================================
# PART A - Network Information and Validation
# ============================================================

print("Network Reliability - Parts A and B")
print("Number of vertices:", len(VERTICES))
print("Number of edges:", len(EDGES))
print("Terminals:", TERMINALS)

# Calculate the degree of each vertex
degree = {vertex: 0 for vertex in VERTICES}

for u, v in EDGES:
    degree[u] += 1
    degree[v] += 1

print("Vertex degrees:", degree)
print("All vertices have degree 3:", all(d == 3 for d in degree.values()))

# Check for duplicate edges
unique_edges = {tuple(sorted(edge)) for edge in EDGES}

print("No duplicate edges:", len(unique_edges) == len(EDGES))

# Check network connectivity
print("All edges UP:", is_network_up(EDGES))
print("All edges DOWN:", is_network_up([]))


# ============================================================
# PART A - Reliability Estimation (Crude Monte Carlo)
# ============================================================

p_values = [
    0.1, 0.2, 0.3, 0.4, 0.5, 0.6,
    0.7, 0.8, 0.9, 0.95, 0.99
]

M_values_a = [1000, 10000]

print("\nPart A - Reliability Results")
print("Terminals:", TERMINALS)
print(f"{'p':<8} {'M=1000':<12} {'M=10000':<12}")
print("-" * 32)

for p in p_values:
    results = []

    for M in M_values_a:
        R = estimate_reliability(p, M)
        results.append(R)

    print(
        f"{p:<8} "
        f"{results[0]:<12.4f} "
        f"{results[1]:<12.4f}"
    )


# ============================================================
# PART A - Five Independent Runs and Relative Error
# ============================================================

p_a = 0.9
N_a = 1000
num_runs_a = 5

print("\nPart A - Five Independent Runs")
print(f"p = {p_a}, N = {N_a}")

five_results = []

for run in range(num_runs_a):
    R = estimate_reliability(p_a, N_a)
    five_results.append(R)
    print(f"Run {run + 1}: {R:.4f}")

# Mean reliability estimate from the five runs
S = sum(five_results) / len(five_results)

# Lecture formula for a single CMC run:
# Var(S_hat) = S * (1 - S) / N
# SD(S_hat) = sqrt(Var(S_hat))
# re(S_hat) = SD(S_hat) / S
#
# The mean of five runs estimates the unknown S.
# N = 1000 is the number of simulations per run.

if S > 0:
    variance = S * (1 - S) / N_a
    standard_deviation = variance ** 0.5
    relative_error = standard_deviation / S
else:
    variance = None
    standard_deviation = None
    relative_error = None

print("\nPart A - Relative Error Results")
print(f"Estimated reliability (S): {S:.4f}")

if relative_error is not None:
    print(f"Variance: {variance:.10f}")
    print(f"Standard deviation: {standard_deviation:.8f}")
    print(f"Relative error: {relative_error:.6f}")
    print(f"Relative error (%): {relative_error * 100:.4f}%")
else:
    print("Relative error cannot be calculated when S = 0.")


# ============================================================
# PART A - Edge Case Tests
# ============================================================

print("\nEdge Case Tests")

R_zero = estimate_reliability(0, 1000)
R_one = estimate_reliability(1, 1000)

print("p = 0, Reliability:", R_zero)
print("p = 1, Reliability:", R_one)

print("p = 0 test passed:", R_zero == 0.0)
print("p = 1 test passed:", R_one == 1.0)


# ============================================================
# PART A - Connectivity Tests
# ============================================================

print("\nConnectivity Tests")

# Test 1: All three terminals are connected
connected_edges = [
    (2, 10), (10, 9), (9, 18), (9, 8), (8, 7)
]

connected = is_network_up(connected_edges)

print("Connected network:", connected)
print("Connected test passed:", connected is True)

# Test 2: Terminal 18 is disconnected
disconnected_edges = [
    (2, 10), (10, 9), (9, 8), (8, 7)
]

disconnected = is_network_up(disconnected_edges)

print("Disconnected network:", disconnected)
print("Disconnected test passed:", disconnected is False)


# ============================================================
# PART B - Table 1: Destruction Spectra
# ============================================================

M_values_b = [1000, 10000, 50000]
spectra = {}

# Generate one independent spectrum for each sample size
for M in M_values_b:
    spectra[M] = estimate_destruction_spectrum(M)

print("\nTable 1 - Destruction Spectra")
print(f"{'i':<6} {'M=1000':<12} {'M=10000':<12} {'M=50000':<12}")
print("-" * 44)

for i in range(len(EDGES)):
    print(
        f"{i + 1:<6} "
        f"{spectra[1000][i]:<12.5f} "
        f"{spectra[10000][i]:<12.5f} "
        f"{spectra[50000][i]:<12.5f}"
    )

print("\nSpectrum Sums:")

for M in M_values_b:
    print(f"M={M}: {sum(spectra[M]):.6f}")


# ============================================================
# PART B - Table 2: Reliability from Destruction Spectrum
# ============================================================

print("\nTable 2 - Reliability from Destruction Spectrum")
print(f"{'p':<8} {'M=1000':<12} {'M=10000':<12} {'M=50000':<12}")
print("-" * 44)

for p in p_values:
    results = []

    for M in M_values_b:
        R = reliability_from_spectrum(spectra[M], p)
        results.append(R)

    print(
        f"{p:<8} "
        f"{results[0]:<12.4f} "
        f"{results[1]:<12.4f} "
        f"{results[2]:<12.4f}"
    )


# ============================================================
# PART B - Table 3: Reliability from Crude Monte Carlo
# ============================================================

print("\nTable 3 - Reliability from Crude Monte Carlo")
print(f"{'p':<8} {'M=1000':<12} {'M=10000':<12} {'M=50000':<12}")
print("-" * 44)

for p in p_values:
    results = []

    for M in M_values_b:
        R = estimate_reliability(p, M)
        results.append(R)

    print(
        f"{p:<8} "
        f"{results[0]:<12.4f} "
        f"{results[1]:<12.4f} "
        f"{results[2]:<12.4f}"
    )


# ============================================================
# PART B - Table 4: Ten Independent Runs and Relative Error
# ============================================================

p_test = 0.95
M_test = 1000
num_tests = 10

ds_results = []
cmc_results = []

# Perform ten independent runs for each method
for run in range(num_tests):

    # Destruction Spectrum estimation
    spectrum = estimate_destruction_spectrum(M_test)
    R_ds = reliability_from_spectrum(spectrum, p_test)
    ds_results.append(R_ds)

    # Crude Monte Carlo estimation
    R_cmc = estimate_reliability(p_test, M_test)
    cmc_results.append(R_cmc)


def calculate_relative_error(results):
    """
    Estimate relative error empirically using
    the sample standard deviation and sample mean.
    """
    average = mean(results)

    if average == 0:
        return None

    standard_deviation = stdev(results)
    return standard_deviation / average


ds_relative_error = calculate_relative_error(ds_results)
cmc_relative_error = calculate_relative_error(cmc_results)

# Display the final Table 4
print("\nTable 4 - Ten Independent Runs and Relative Error")
print(f"p = {p_test}, M = {M_test}")
print(f"{'Run':<8} {'Destruction Spectrum':<24} {'CMC':<12}")
print("-" * 46)

for i in range(num_tests):
    print(
        f"{i + 1:<8} "
        f"{ds_results[i]:<24.6f} "
        f"{cmc_results[i]:<12.6f}"
    )

print("-" * 46)

if ds_relative_error is not None and cmc_relative_error is not None:
    print(
        f"{'r.e. (%)':<8} "
        f"{ds_relative_error * 100:<24.4f} "
        f"{cmc_relative_error * 100:<12.4f}"
    )
else:
    print("Relative error could not be calculated.")
