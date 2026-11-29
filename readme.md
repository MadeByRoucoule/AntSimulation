
# Ant Simulation

A Python-based ant colony simulation designed to explore and study
individual ant behavior and collective intelligence.

The goal is to reproduce complex colony behaviors through simple
individual rules and environmental interactions.

## Current features — v0.1.0

- Autonomous ant movement
- Semi-random exploration
- Vector-based movement
- Boundary collision handling
- Delta time-based movement
- Configurable simulation parameters
- Support for multiple independent ants

## Roadmap

- [x] Autonomous movement
- [ ] Environment and foraging area
- [ ] Nest and chambers
- [ ] Food detection and collection
- [ ] Pheromone communication
- [ ] Collective intelligence
- [ ] Queen and reproduction
- [ ] Population management
- [ ] Temperature and humidity
- [ ] Scientific statistics and visualization
- [ ] Frame rate-independent behavioral simulation

## Installation

Requires Python 3 and Pygame.

```bash
pip install -r requirements.txt
python main.py
```

## Project structure

```
AntSimulation/
├── main.py          # Main simulation loop
├── ant.py           # Individual ant behavior
├── config.py        # Simulation settings
├── requirements.txt # Dependencies
├── README.md
└── .gitignore
```

## Development

This project is currently in early development.

The simulation uses an agent-based modeling approach to explore
emergent behaviors in ant colonies.

It is an experimental project, not yet a scientifically validated model.
