<div align="center">

# 🏙️ Smart Cairo Transportation Network Optimization

**Graph algorithms, dynamic programming, greedy methods and a simple traffic predictor applied to a 25-location model of Greater Cairo — with a Tkinter GUI, a CLI and a test suite.**

[![tests](https://github.com/yomnaElmenawy/AlgoritmProject/actions/workflows/tests.yml/badge.svg)](https://github.com/yomnaElmenawy/AlgoritmProject/actions/workflows/tests.yml)
[![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![NetworkX](https://img.shields.io/badge/NetworkX-graphs-4C72B0?style=flat-square)](https://networkx.org)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-plots-11557C?style=flat-square)](https://matplotlib.org)

[Overview](#-overview) · [Algorithms](#-algorithms) · [Structure](#-project-structure) · [Setup](#-setup) · [Tests](#-tests) · [Demo](#-demo--report)

</div>

---

## 📌 Overview

Built for the **Design and Analysis of Algorithms** course (CSE112) at Alamein International University (AIU). The system models Greater Cairo as a weighted graph of **25 locations** (15 districts and 10 key facilities such as hospitals, the airport and Ramses Station) with real latitude/longitude, and uses it to tackle routing, emergency response, transit scheduling, road maintenance and signal timing.

---

## 🧠 Algorithms

| Problem | Technique | Where |
|---|---|---|
| Cost-efficient road network | **Kruskal** and **Prim** MST (population-priority variant) | `algorithms/mst.py` |
| Everyday route planning | **Dijkstra**, plus a time-dependent variant for morning / evening / night traffic | `algorithms/dijkstra.py` |
| Alternative routes | DFS enumeration of simple paths, sorted by travel time | `algorithms/dijkstra.py` |
| Ambulance routing | **A\*** with a GPS-distance heuristic toward hospitals | `algorithms/astar.py` |
| Bus scheduling | **Dynamic programming** (0/1 knapsack over time slots) | `algorithms/Dynamic.py` |
| Road maintenance budget | **Dynamic programming** (knapsack on condition × priority) | `algorithms/Dynamic.py` |
| Repeated route queries | Memoization cache over Dijkstra | `algorithms/Dynamic.py` |
| Traffic signal timing | **Greedy** proportional green-time allocation + emergency preemption | `algorithms/greedy.py` |
| Departure-time advice | Rule-based predictor over hourly traffic factors that updates from completed trips | `algorithms/ml_predictor.py` |

### Complexity

| Algorithm | Time | Space |
|---|---|---|
| Kruskal | O(E log E) | O(V + E) |
| Prim | O(E log V) | O(V + E) |
| Dijkstra | O((V + E) log V) | O(V) |
| A\* | O(b^d) worst case | O(b^d) |
| Bus scheduling DP | O(buses × slots) | O(buses × slots) |
| Maintenance DP | O(roads × budget) | O(roads × budget) |
| Greedy signals | O(n) | O(n) |

---

## 📁 Project Structure

```
AlgoritmProject/
├── algorithms/
│   ├── core_data.py      # Cairo network: 25 nodes, roads, traffic multipliers
│   ├── graph.py          # Generic graph helper (JSON loading)
│   ├── mst.py            # Kruskal & Prim
│   ├── dijkstra.py       # Dijkstra, time-dependent routing, all-paths search
│   ├── astar.py          # A* emergency routing
│   ├── Dynamic.py        # DP: bus scheduling, maintenance, memoization
│   ├── greedy.py         # Greedy signal timing & preemption
│   └── ml_predictor.py   # Traffic predictor & route suggestions
├── visualization/
│   ├── map_draw.py       # NetworkX map drawn on real coordinates
│   └── charts.py         # Comparison charts
├── tests/                # unittest / pytest suite
├── docs/                 # Presentation (PDF) and demo video
├── gui.py                # Tkinter GUI (recommended)
├── app.py                # Interactive command-line interface
├── simulation.py         # Accident-and-reroute simulation demo
└── requirements.txt
```

---

## 🚀 Setup

**Prerequisites:** Python 3.8+ (Tkinter is included with most Python installs; on Debian/Ubuntu install `python3-tk`).

```bash
git clone https://github.com/yomnaElmenawy/AlgoritmProject.git
cd AlgoritmProject
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Run

```bash
python gui.py          # GUI with animated map, routing, MST and scheduling
python app.py          # Command-line menu
python simulation.py   # Simulates a road closure and finds a detour
```

---

## ✅ Tests

```bash
python -m pytest            # or: python -m unittest discover tests
```

The suite covers Dijkstra, A\*, both MST algorithms, the all-paths search, both DP problems and the greedy signal planner. The DP and path tests check results against **brute-force answers** on small inputs, so they verify correctness rather than just "it runs".

---

## 🎬 Demo & Report

- 📽️ [Demo video](docs/demo.mp4)
- 📑 [Presentation](docs/presentation.pdf)

---

## 👥 Contributors

- Moataz Moamen — 23102156
- Farah Ghassan — 23101583
- Yomna Mohamed Fekry — 23101506
- Wesam Kamal — 23101501
- Habiba Hamada — 23101382
- Rawan Osama — 23101891

*Algorithms & UI development — Alamein International University (AIU).*

---

## 📄 License

Academic coursework for CSE112 at AIU.
