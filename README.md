
# Network Reliability - Crude Monte Carlo (CMC)

## Project Overview

This project estimates network reliability using the
Crude Monte Carlo (CMC) simulation method.

The network consists of 20 vertices and 30 undirected edges.
All vertices are perfectly reliable, and each edge
operates independently with probability p.

The network is considered operational (UP) when
all three terminals (2, 7, 18) are connected
through operational edges.

## Project Files

- `network_graph.py` - Defines the vertices, edges, and terminals.
- `connectivity.py` - Checks terminal connectivity using DSS (Union-Find).
- `monte_carlo.py` - Implements the Crude Monte Carlo simulation.
- `main.py` - Runs the simulations, calculates relative error,
  displays results, and performs validation tests.

## Simulation Method

For each simulation:

1. Generate an independent random number between 0 and 1 for each edge.
2. If the random number is less than or equal to p,
   the edge is UP; otherwise, it is DOWN.
3. Check whether all three terminals are connected
   using DSS (Union-Find).
4. If the terminals are connected, count the simulation as successful.

Repeat the process M times.

The estimated network reliability is:

R_hat = r / M

where:
- r is the number of successful simulations.
- M is the total number of simulations.

## Simulation Parameters

The following probabilities are evaluated:

p = 0.1, 0.2, 0.3, 0.4, 0.5, 0.6,
    0.7, 0.8, 0.9, 0.95, 0.99

For each probability, two sample sizes are used:

- M = 1,000
- M = 10,000

The results are displayed in a table for comparison.

## Part E - Relative Error

Five independent runs are performed with:

- p = 0.9
- N = 1,000 simulations per run

Each run produces an independent reliability estimate.

The mean of the five estimates is calculated and used
to approximate the unknown true network reliability S.

Following the variance-based formula presented in the lecture,
the relative error is estimated in three steps.

### Step 1 - Variance

Var(S_hat) = S * (1 - S) / N

### Step 2 - Standard Deviation

SD(S_hat) = sqrt(Var(S_hat))

### Step 3 - Relative Error

re(S_hat) = SD(S_hat) / E(S_hat)

Since E(S_hat) = S, the mean reliability estimate
from the five runs is substituted for the unknown S.

This gives the estimated relative standard error
for a single run of N = 1,000 simulations.

The program displays the mean reliability,
estimated variance, standard deviation,
and estimated relative error, including its percentage.

Because Monte Carlo simulations use random sampling,
the numerical results may differ between executions.

## How to Run

Python is required. No external libraries are needed.

Open a terminal in the project directory and run:

```bash
python main.py
```

## Validation Tests

The program includes the following checks:

- Network structure: 20 vertices and 30 edges.
- Every vertex has degree 3.
- No duplicate edges.
- Connectivity when all edges are UP or DOWN.
- Edge cases for p = 0 and p = 1.
- Connected and disconnected terminal configurations.

## Output

The program displays:

- Network information and structural validation results.
- Reliability estimates for different p and M values.
- Five independent reliability estimates for Part E.
- Mean estimated reliability.
- Estimated variance and standard deviation.
- Estimated relative error and percentage.
- Edge case and connectivity test results.
