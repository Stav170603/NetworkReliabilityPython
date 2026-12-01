
from network_graph import VERTICES, EDGES, TERMINALS
from connectivity import is_network_up
from monte_carlo import estimate_reliability


# Part A-B: Network Information and Validation

print("Network Reliability - Crude Monte Carlo")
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

# Test network connectivity
print("All edges UP:", is_network_up(EDGES))
print("All edges DOWN:", is_network_up([]))


# Part C-D: Reliability Estimation Table

# Simulation parameters
p_values = [
    0.1, 0.2, 0.3, 0.4, 0.5, 0.6,
    0.7, 0.8, 0.9, 0.95, 0.99
]

M_values = [1000, 10000]

# Display reliability results
print("\nReliability Results")
print("Terminals:", TERMINALS)
print(f"{'p':<8} {'M=1000':<12} {'M=10000':<12}")
print("-" * 32)

for p in p_values:
    results = []

    for M in M_values:
        R = estimate_reliability(p, M)
        results.append(R)

    print(f"{p:<8} {results[0]:<12.4f} {results[1]:<12.4f}")


# Part E: Five Runs and Relative Error

# Parameters for Part E
p = 0.9
N = 1000
num_runs = 5

print("\nPart E - Five Independent Runs")
print(f"p = {p}, N = {N}")

# Perform five independent estimations
five_results = []

for run in range(num_runs):
    R = estimate_reliability(p, N)
    five_results.append(R)
    print(f"Run {run + 1}: {R:.4f}")

# Calculate the mean estimated reliability
S = sum(five_results) / len(five_results)

# Calculate relative error using the lecture formula:
# Var(S_hat) = S * (1 - S) / N
# SD(S_hat) = sqrt(Var(S_hat))
# re(S_hat) = SD(S_hat) / E(S_hat)
# The mean of the five runs is used to estimate S.
# N = 1000 refers to the simulations in one run.

if S > 0:
    variance = S * (1 - S) / N
    standard_deviation = variance ** 0.5
    relative_error = standard_deviation / S
else:
    variance = None
    standard_deviation = None
    relative_error = None

# Display final results
print("\nPart E - Results")
print(f"Estimated reliability (S): {S:.4f}")

if relative_error is not None:
    print(f"Variance: {variance:.10f}")
    print(f"Standard deviation: {standard_deviation:.8f}")
    print(f"Relative error: {relative_error:.6f}")
    print(f"Relative error (%): {relative_error * 100:.4f}%")
else:
    print("Relative error cannot be calculated when S = 0.")


# Edge Case Tests

print("\nEdge Case Tests")

R_zero = estimate_reliability(0, 1000)
R_one = estimate_reliability(1, 1000)

print("p = 0, Reliability:", R_zero)
print("p = 1, Reliability:", R_one)

print("p = 0 test passed:", R_zero == 0.0)
print("p = 1 test passed:", R_one == 1.0)


# Connectivity Tests

print("\nConnectivity Tests")

# Test 1: All three terminals are connected
connected_edges = [(2, 10), (10, 9), (9, 18), (9, 8), (8, 7)]

print("Connected network:", is_network_up(connected_edges))
print("Connected test passed:", is_network_up(connected_edges) == True)

# Test 2: Terminal 18 is disconnected
disconnected_edges = [(2, 10), (10, 9), (9, 8), (8, 7)]

print("Disconnected network:", is_network_up(disconnected_edges))
print("Disconnected test passed:", is_network_up(disconnected_edges) == False)


# Part B - Destruction Spectrum, Table 1

from destruction_spectrum import estimate_destruction_spectrum

print("\nTable 1 - Destruction Spectra")

M_values_ds = [1000, 10000, 50000]
spectra = {}

for M in M_values_ds:
    spectra[M] = estimate_destruction_spectrum(M)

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
for M in M_values_ds:
    print(f"M={M}: {sum(spectra[M]):.6f}")


# Part B - Table 2: Reliability from Destruction Spectrum

from destruction_spectrum import reliability_from_spectrum

print("\nTable 2 - Reliability from Destruction Spectrum")

print(f"{'p':<8} {'M=1000':<12} {'M=10000':<12} {'M=50000':<12}")
print("-" * 44)

for p in p_values:
    results = []

    for M in M_values_ds:
        R = reliability_from_spectrum(spectra[M], p)
        results.append(R)

    print(
        f"{p:<8} "
        f"{results[0]:<12.4f} "
        f"{results[1]:<12.4f} "
        f"{results[2]:<12.4f}"
    )


# Part B - Table 3: Reliability using Crude Monte Carlo

print("\nTable 3 - Reliability from Crude Monte Carlo")

print(f"{'p':<8} {'M=1000':<12} {'M=10000':<12} {'M=50000':<12}")
print("-" * 44)

for p in p_values:
    results = []

    for M in M_values_ds:
        R = estimate_reliability(p, M)
        results.append(R)

    print(
        f"{p:<8} "
        f"{results[0]:<12.4f} "
        f"{results[1]:<12.4f} "
        f"{results[2]:<12.4f}"
    )

# Part B - Table 4: Ten Independent Runs

p_test = 0.95
M_test = 1000
num_tests = 10

ds_results = []
cmc_results = []

for run in range(num_tests):
    # Generate a new Destruction Spectrum
    spectrum = estimate_destruction_spectrum(M_test)

    # Estimate reliability using the spectrum
    R_ds = reliability_from_spectrum(spectrum, p_test)
    ds_results.append(R_ds)

    # Estimate reliability using CMC
    R_cmc = estimate_reliability(p_test, M_test)
    cmc_results.append(R_cmc)

print("\nTable 4 - Ten Independent Runs")
print(f"{'i':<6} {'Destruction Spectrum':<24} {'CMC':<12}")
print("-" * 44)

for i in range(num_tests):
    print(
        f"{i + 1:<6} "
        f"{ds_results[i]:<24.6f} "
        f"{cmc_results[i]:<12.6f}"
    )
