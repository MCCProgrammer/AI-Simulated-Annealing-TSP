# 🗺️ Simulated Annealing for the TSP — Artificial Intelligence

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-1f2328?style=flat-square&logo=python&logoColor=white">
  <img alt="Course" src="https://img.shields.io/badge/Course-Artificial%20Intelligence%20(AI)-1f2328?style=flat-square">
  <img alt="Year" src="https://img.shields.io/badge/2025%2F26-3rd%20year%2C%201st%20semester-1f2328?style=flat-square">
</p>

Assignment of *Inteligência Artificial* (Artificial Intelligence, AI), Computer Science degree at **NOVA School of Science and Technology (FCT NOVA)**.

## About

Solves the **Travelling Salesman Problem** — the shortest round trip that visits a set of cities once — with **simulated annealing**, a local search that sometimes accepts worse solutions so it can escape local minima, less and less often as the "temperature" cools down.

- Cities and road distances come from `distances.txt` (21 Portuguese-style towns); any subset of them can be solved.
- **Neighbourhood:** a **2-opt** move — reverse the segment between two random positions of the tour.
- **Cooling schedule:** the initial temperature is derived from the problem's distances, then decays geometrically (×0.95), with more iterations at each step as it gets colder; the search stops when the temperature drops below 0.01 or after an iteration limit.
- Prints the best route and statistics: runtime, temperatures, iterations, accepted/rejected moves and the improvement over the initial tour.

## Running it

Requires Python 3 (no extra packages).

```bash
python3 main.py examples.txt   # solve every example in the file
python3 main.py                # interactive menu: type your own list of cities
```

```text
Line 7: 6 cities
Cities: Atroeira, Douro, Pinhal, Teixoso, Ulgueira, Vilar
Best route: Vilar -> Ulgueira -> Douro -> Teixoso -> Pinhal -> Atroeira -> Vilar
Total cost: 700 km

Runtime: 1.698 seconds
Initial Temperature: 289.982
Total Iterations: 478,120
Acceptance Rate: 0.016
Initial Cost: 1010.00 km
Final Cost: 700.00 km
Improvement: 30.69%
```

`simple_main.py` is a simpler, non-interactive entry point.

## What I learned

- Local search and metaheuristics for combinatorial optimisation
- Designing a neighbourhood (2-opt) and tuning a cooling schedule
- Measuring an algorithm's behaviour with statistics

## Authors

- **Miguel Carmo** ([@MCCProgrammer](https://github.com/MCCProgrammer))
- **Tomás Ramos Alves** ([@Alvesss04](https://github.com/Alvesss04))

---

<sub>The assignment statements are not included in this repository, as they belong to the course's teaching staff. This is a student project shared for portfolio purposes.</sub>

<sub>The distance table `distances.txt` was provided by the course.</sub>
