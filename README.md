# Network Reliability - Crude Monte Carlo (CMC) and Destruction Spectrum

## Project Overview

This project estimates network reliability using two simulation methods:

1. Crude Monte Carlo (CMC).
2. Destruction Spectrum (D-Spectrum).

The project consists of two parts:

- **Part A:** Network reliability estimation using Crude Monte Carlo.
- **Part B:** Network reliability estimation using Destruction Spectrum and comparison with Crude Monte Carlo.

The network consists of 20 vertices and 30 undirected edges, representing a dodecahedron graph.

All vertices are perfectly reliable, and each edge operates independently with probability p.

The network is considered operational (UP) when all three terminals (2, 7, 18) are connected through operational edges.

## Project Files

- `network_graph.py` - Defines the vertices, edges, and terminals.
- `connectivity.py` - Checks terminal connectivity using DSS (Union-Find).
- `monte_carlo.py` - Implements the Crude Monte Carlo simulation.
- `destruction_spectrum.py` - Implements Destruction Spectrum simulation and reliability estimation.
- `main.py` - Runs Parts A and B, displays the results, calculates relative errors, and performs validation tests.

No external Python libraries are required.

---

## Part A - Crude Monte Carlo

### Simulation Method

For each simulation:

1. Generate an independent random number between 0 and 1 for each edge.
2. If the random number is less than or equal to p, the edge is UP; otherwise, it is DOWN.
3. Check whether all three terminals are connected using DSS (Union-Find).
4. If the terminals are connected, count the simulation as successful.

Repeat the process M times.

The estimated network reliability is:

\[
\hat{R}=\frac{r}{M}
\]

Where:

- r is the number of successful simulations.
- M is the total number of simulations.

### Simulation Parameters

The following probabilities are evaluated:

`p = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.99]`

For each probability, two sample sizes are used:

- M = 1,000
- M = 10,000

The results are displayed in a reliability comparison table.

### Part A - Five Independent Runs and Relative Error

Five independent runs are performed with:

- p = 0.9
- N = 1,000 simulations per run

Each run produces an independent reliability estimate.

The mean of the five estimates is calculated and used to approximate the unknown true network reliability S.

Following the variance-based formula presented in the lecture, the estimated relative error is calculated in three steps.

**Step 1 - Variance**

\[
\operatorname{Var}(\hat S)\approx\frac{S(1-S)}{N}
\]

**Step 2 - Standard Deviation**

\[
SD(\hat S)=\sqrt{\operatorname{Var}(\hat S)}
\]

**Step 3 - Relative Error**

\[
re(\hat S)=\frac{SD(\hat S)}{E(\hat S)}
\]

Since the expected value of the CMC estimator equals S, the mean reliability estimate from the five runs is substituted for the unknown S.

This provides an estimated relative standard error for a single run with N = 1,000 simulations, rather than for the mean of all five runs.

The program displays the mean estimated reliability, variance, standard deviation, and relative error.

---

## Part B - Destruction Spectrum and CMC Comparison

### Destruction Spectrum Method

The Destruction Spectrum estimates the probability that a network fails after the removal of a particular edge in a randomly generated edge-removal permutation.

The spectrum is represented by:

\[
Sp=[f_1,f_2,\ldots,f_n]
\]

Where:

- n = 30 is the total number of edges.
- f_r is the probability that the network first becomes disconnected after the r-th edge removal.

### Destruction Spectrum Simulation Algorithm

For each simulation:

1. Start with all 30 edges operational.
2. Generate a random permutation of the edges.
3. Remove the edges one at a time in the generated order.
4. After each removal, check whether terminals (2, 7, 18) remain connected.
5. Identify the first removal position at which the network becomes disconnected. This position is called the anchor.
6. Increment the counter corresponding to the anchor.

Repeat the process M times.

Each spectrum component is estimated by:

\[
\hat f_r=\frac{a_r}{M}
\]

Where:

- a_r is the number of simulations in which the network first failed at removal position r.
- M is the number of simulated permutations.

The estimated spectrum contains 30 components, and their sum should equal 1.

### Table 1 - Destruction Spectra

Three independent Destruction Spectra are generated using:

- M = 1,000
- M = 10,000
- M = 50,000

The table displays the estimated spectrum components for all 30 edge-removal positions.

The program also prints the sum of each spectrum to verify that it equals 1.

### Table 2 - Reliability from Destruction Spectrum

Each generated Destruction Spectrum is used to estimate network reliability for the following probabilities:

`p = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.99]`

Let q = 1 - p.

Following the lecture formulas, the probability of network failure is:

\[
F_s=\sum_{r=1}^{n}f_rF_{(r)}
\]

Where:

\[
F_{(r)}=\sum_{k=r}^{n}\binom{n}{k}q^kp^{n-k}
\]

Network reliability is then calculated as:

\[
R(p)=1-F_s
\]

The program estimates reliability using each of the three simulated spectra and displays the results in Table 2.

### Table 3 - Reliability from Crude Monte Carlo

The same network reliability values are estimated using Crude Monte Carlo with:

- M = 1,000
- M = 10,000
- M = 50,000

The same 11 values of p are evaluated.

The results are displayed in Table 3, allowing comparison between the two simulation methods under the same sample sizes.

### Table 4 - Ten Independent Runs and Relative Error

Ten independent reliability estimations are performed using each method with:

- p = 0.95
- M = 1,000 simulations per run
- 10 independent runs per method

For Destruction Spectrum, a new random spectrum is generated during every run and used to estimate reliability.

For CMC, each run independently estimates reliability using 1,000 simulated network states.

The program displays the ten reliability estimates from both methods in the same table.

### Empirical Relative Error

The current implementation estimates relative error using the sample mean and sample standard deviation of the ten independent reliability estimates.

For estimates R_1, ..., R_10, let:

\[
\bar R=\frac{1}{10}\sum_{i=1}^{10}R_i
\]

The sample standard deviation is:

\[
s_R=\sqrt{\frac{1}{9}\sum_{i=1}^{10}(R_i-\bar R)^2}
\]

The empirical relative error is estimated by:

\[
\widehat{re}=\frac{s_R}{\bar R}
\]

The result is multiplied by 100 to display the percentage.

This measures the observed relative variability of an individual run's reliability estimator, based on ten independent runs. It does not represent the relative standard error of their average.

**Methodological note:** The lecture presents the general definition of relative error, but the specific use of sample standard deviation across ten independent runs for Part B is pending confirmation from the lecturer. The calculation will be updated if a different method is required.

---

## Validation Tests

The program performs the following checks:

- The network contains 20 vertices and 30 edges.
- Every vertex has degree 3.
- The graph contains no duplicate edges.
- The network is operational when all edges are UP.
- The network is disconnected when all edges are DOWN.
- CMC reliability equals 0 when p = 0.
- CMC reliability equals 1 when p = 1.
- Selected connected and disconnected terminal configurations are classified correctly.
- Each simulated Destruction Spectrum sums to 1.

The Destruction Spectrum and CMC reliability estimates can also be compared for consistency.

---

## How to Run

Python 3 is required. No external libraries are needed.

Open a terminal in the project directory and run:

```bash
python main.py
```

The program executes both project parts and prints the results.

---

## Program Output

The program displays:

**Part A**
- Network information and structural validation.
- Crude Monte Carlo reliability results.
- Five independent CMC estimates.
- Estimated variance, standard deviation, and relative error.
- Edge-case and connectivity test results.

**Part B**
- Table 1: Three Destruction Spectra for different sample sizes.
- Table 2: Reliability estimates from Destruction Spectrum.
- Table 3: Reliability estimates from Crude Monte Carlo.
- Table 4: Ten independent estimates per method, with estimated empirical relative errors.

Because both methods use random sampling, numerical results may differ between executions.

## Project Status

- Part A: Implemented and tested.
- Part B: Simulation methods and all four output tables implemented.
- Part B relative error: Empirical calculation implemented; lecturer confirmation pending.