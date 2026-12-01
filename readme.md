# Ant Simulation

A Python-based ant colony simulation designed to explore individual ant behavior, environmental interactions and collective intelligence.

The goal is to reproduce complex colony behaviors through simple individual rules.

## Current features — v0.2.0

- Autonomous ant movement and semi-random exploration
- Vector-based movement with delta time
- Procedurally generated foraging area
- Randomly distributed obstacles
- Procedural underground nest using Perlin noise
- Connected tunnel networks using Flood Fill
- Unified pixel-based collision map
- Collision reflection using estimated normal vectors
- Substep movement to reduce tunneling
- Procedural ant and rock sprites
- Textured terrain and underground galleries
- Real-time population statistics
- FPS monitoring and performance graph
- Full simulation reset

## Roadmap

- [x] v0.1.0 — Autonomous ant movement
- [x] v0.2.0 — Environment and procedural nest
- [ ] v0.3.0 — Food detection and collection
- [ ] v0.4.0 — Pheromone communication
- [ ] v0.5.0 — Queen and reproduction
- [ ] v0.6.0 — Social behavior and colony organization
- [ ] v0.7.0 — Environmental conditions
- [ ] v0.8.0 — Advanced user interface
- [ ] v0.9.0 — Scientific statistics and analysis
- [ ] v1.0.0 — First stable release

## Installation

Requires Python 3, Pygame and perlin-noise.

```bash
pip install -r requirements.txt
python main.py
```

## Project structure

```text
AntSimulation/
├── main.py
├── ant.py
├── world.py
├── nest.py
├── obstacle.py
├── ui.py
├── config.py
├── requirements.txt
├── readme.md
└── .gitignore
```

## Performance

Initial benchmarks with a 60 FPS limit:

| Population | FPS |
|---:|---:|
| 100 | 61 |
| 500 | 60 |
| 1,000 | 40 |
| 2,500 | 6 |
| 5,000 | 3 |

These measurements were taken during development and may vary depending on hardware and subsequent changes.

## Known limitations

- World generation can take several seconds.
- Large populations require further optimization.
- Collision detection is approximate.
- Some narrow underground passages may be inaccessible.
- Random exploration behavior is not fully frame rate independent.

## Development

This project uses an agent-based modeling approach to explore emergent behaviors in ant colonies.

It is an experimental project, not yet a scientifically validated model.