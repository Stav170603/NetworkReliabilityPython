
import random
from network_graph import EDGES
from connectivity import is_network_up
from math import comb

def find_anchor():
    # Start with all edges operational
    active_edges = EDGES.copy()

    # Generate a random permutation
    removal_order = EDGES.copy()
    random.shuffle(removal_order)

    # Remove edges one by one
    for i, edge in enumerate(removal_order, start=1):
        active_edges.remove(edge)

        # Find the first removal that disconnects the terminals
        if not is_network_up(active_edges):
            return i


def calculate_destruction_counts(M):
    # Initialize counters for all possible failure positions
    n = len(EDGES)
    counts = [0] * n

    # Repeat the simulation M times
    for simulation in range(M):
        anchor = find_anchor()
        counts[anchor - 1] += 1

    return counts


def estimate_destruction_spectrum(M):
    # Calculate the number of failures at each position
    counts = calculate_destruction_counts(M)

    # Estimate f_i = a_i / M
    spectrum = [count / M for count in counts]

    return spectrum

def reliability_from_spectrum(spectrum, p):
    n = len(spectrum)
    q = 1 - p

    # Calculate network failure probability
    failure_probability = 0.0

    for r in range(1, n + 1):

        # F_(r): probability that at least r edges fail
        F_r = 0.0

        for k in range(r, n + 1):
            F_r += comb(n, k) * (q ** k) * (p ** (n - k))

        # Add the contribution of f_r
        failure_probability += spectrum[r - 1] * F_r

    # Network reliability = probability of being UP
    reliability = 1 - failure_probability

    return reliability
