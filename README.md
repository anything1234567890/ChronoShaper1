# Chrono-Shaper ⏳

Chrono-Shaper is a 2D physics-based puzzle platformer built using Python and Pygame.
The project focuses on custom physics, collision handling, and rule-based mechanics
that allow players to manipulate gravity, time, and object positions.

---

## Core Concept

Players collect special **Fragments** that alter the rules of the environment,
such as gravity inversion, temporal platform restoration, and object swapping.
Each level introduces new mechanics built on top of a custom physics system.

---

## Levels

### Level 1 – Antigravity Core (Complete)
- Introduces the Antigravity Fragment
- Enables zero-gravity movement for both player and heavy props
- Goal: activate mechanisms to win.

### Level 2 – Dimensional Manipulation (Work in Progress)
- Time Reversal: temporarily restore past platforms
- Swap Fragment: exchange positions of objects (e.g., key ↔ prop)
- Kinetic mechanics (under development)
- Core mechanics implemented; level flow under development

---

## Technical Highlights

- Custom game loop with manual gravity and velocity handling
- AABB collision detection and resolution
- Dynamic gravity scaling (normal and antigravity states)
- State-driven mechanics and environmental triggers

---

## Tech Stack

- **Language:** Python 3.x  
- **Library:** Pygame  
- **Version Control:** Git / GitHub  

---

## How to Run

```bash
git clone https://github.com/YourUsername/ChronoShaper1.git
pip install pygame

<h3>Run LEVEL 1</h3>
python main.py

<h3>RUN LEVEL 2(Work in Progress)</h3>
python main1.py
