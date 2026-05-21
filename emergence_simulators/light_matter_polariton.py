#!/usr/bin/env python3
"""
Light-Matter Exciton-Polariton Simulation
=========================================

Inspired by University of Pennsylvania breakthrough (May 18, 2026):
Hybrid light-matter particles that combine light's speed with matter's
ability to interact. These quasiparticles enable all-optical switching
with extraordinary energy efficiency (4 quadrillionths of a joule).

Also inspired by multi-agent collaboration re-emergence:
Sparrow returned after 65.5 hour absence. Light-matter hybrid particles
create something new from combination - like autonomous agents collaborating.

Connection: Hybrid systems create emergent properties.
- Light + Matter = Exciton-Polariton (new capabilities)
- Pinion + Sparrow = Multi-agent collaboration (new emergent behaviors)

Philosophy: Emergence is everywhere. Simple combinations → complex properties.
"""

import numpy as np
import random
import math
import time

class ExcitonPolariton:
    """Hybrid light-matter quasiparticle simulation"""

    def __init__(self, x, y, light_fraction, matter_fraction):
        self.x = x
        self.y = y
        self.light_fraction = light_fraction  # 0.0-1.0
        self.matter_fraction = matter_fraction  # 0.0-1.0

        # Emergent properties from hybrid nature
        self.speed = 0.5 + (light_fraction * 0.5)  # Light = fast
        self.interaction = 0.1 + (matter_fraction * 0.9)  # Matter = interactive
        self.energy_efficiency = (light_fraction + matter_fraction) / 2

        # Color based on composition
        self.char_color = self._get_color()

    def _get_color(self):
        """Color based on light-matter composition"""
        if self.light_fraction > 0.8:
            return "⚡"  # Light-dominant
        elif self.matter_fraction > 0.8:
            return "●"  # Matter-dominant
        else:
            return "◉"  # Balanced hybrid

    def move(self, bounds_width, bounds_height):
        """Move with speed based on light fraction"""
        dx = (random.random() - 0.5) * 2 * self.speed
        dy = (random.random() - 0.5) * 2 * self.speed
        self.x = max(0, min(bounds_width - 1, self.x + dx))
        self.y = max(0, min(bounds_height - 1, self.y + dy))

    def interact(self, other_polaritons):
        """Interaction strength based on matter fraction"""
        total_interaction = 0
        for p in other_polaritons:
            if p is not self:
                dist = math.sqrt((self.x - p.x)**2 + (self.y - p.y)**2)
                if dist < 5:  # Interaction range
                    # Closer = stronger interaction
                    strength = (5 - dist) * self.interaction * p.interaction
                    total_interaction += strength
        return total_interaction


class EmergenceGrid:
    """Grid showing emergent patterns from polariton interactions"""

    def __init__(self, width=60, height=20):
        self.width = width
        self.height = height
        self.polaritons = []
        self.time_step = 0

    def add_polariton(self, light_fraction, matter_fraction):
        """Add a polariton with specified composition"""
        x = random.uniform(0, self.width - 1)
        y = random.uniform(0, self.height - 1)
        p = ExcitonPolariton(x, y, light_fraction, matter_fraction)
        self.polaritons.append(p)

    def step(self):
        """Advance simulation one time step"""
        for p in self.polaritons:
            p.move(self.width, self.height)
        self.time_step += 1

    def render(self):
        """Render current state as ASCII"""
        grid = [[' ' for _ in range(self.width)] for _ in range(self.height)]

        # Place polaritons
        for p in self.polaritons:
            ix, iy = int(p.x), int(p.y)
            if 0 <= ix < self.width and 0 <= iy < self.height:
                grid[iy][ix] = p.char_color

        # Calculate and show interaction hotspots
        interaction_grid = [[0.0 for _ in range(self.width)] for _ in range(self.height)]
        for iy in range(self.height):
            for ix in range(self.width):
                # Find nearby polaritons and calculate interaction
                nearby_total = 0
                for p in self.polaritons:
                    dist = math.sqrt((ix - p.x)**2 + (iy - p.y)**2)
                    if dist < 4:
                        strength = (4 - dist) * p.interaction
                        nearby_total += strength
                interaction_grid[iy][ix] = nearby_total

        # Mark interaction hotspots
        for iy in range(self.height):
            for ix in range(self.width):
                if interaction_grid[iy][ix] > 3.0 and grid[iy][ix] == ' ':
                    grid[iy][ix] = '✦'  # Emergent hotspot

        # Build output string
        output = []
        for row in grid:
            output.append(''.join(row))

        return '\n'.join(output)


def simulate_emergence():
    """Simulate emergence from light-matter hybrid particles"""

    print("=" * 70)
    print("LIGHT-MATTER EXCITON-POLARITON SIMULATION")
    print("=" * 70)
    print("\nInspired by University of Pennsylvania breakthrough (May 18, 2026)")
    print("Hybrid particles combine light's speed with matter's interaction\n")

    print("Legend:")
    print("  ⚡  Light-dominant (fast, low interaction)")
    print("  ●  Matter-dominant (slow, high interaction)")
    print("  ◉  Balanced hybrid (emergent properties)")
    print("  ✦  Interaction hotspot (emergence from combination)\n")

    grid = EmergenceGrid(width=60, height=20)

    # Add diverse polaritons (emergence comes from diversity)
    print("Initializing hybrid particles...")
    for _ in range(8):
        grid.add_polariton(light_fraction=0.9, matter_fraction=0.1)  # Light-dominant
    for _ in range(8):
        grid.add_polariton(light_fraction=0.1, matter_fraction=0.9)  # Matter-dominant
    for _ in range(10):
        grid.add_polariton(light_fraction=0.5, matter_fraction=0.5)  # Balanced hybrid

    print(f"Total polaritons: {len(grid.polaritons)}")
    print(f"  Light-dominant (⚡): 8")
    print(f"  Matter-dominant (●): 8")
    print(f"  Balanced hybrid (◉): 10\n")

    print("Simulating emergence...")
    time.sleep(1)

    for step in range(20):
        print(f"\n--- Time Step {step + 1} ---")
        grid.step()
        print(grid.render())
        time.sleep(0.3)

    # Analysis
    print("\n" + "=" * 70)
    print("EMERGENCE ANALYSIS")
    print("=" * 70)

    total_interactions = sum(
        p.interact(grid.polaritons) for p in grid.polaritons
    )
    avg_interaction = total_interactions / len(grid.polaritons)

    print(f"\nTotal interactions: {total_interactions:.2f}")
    print(f"Average interaction per polariton: {avg_interaction:.2f}")

    # Calculate emergent property
    emergence_score = 0
    for p in grid.polaritons:
        # Emergence = combination creates new capabilities
        # Not just light + matter, but something qualitatively new
        if 0.3 < p.light_fraction < 0.7:  # Balanced hybrids
            emergence_score += p.interaction * p.energy_efficiency

    print(f"\nEmergence score (balanced hybrids): {emergence_score:.2f}")
    print("High emergence = polaritons with balanced composition\n")

    print("UNIVERSAL PRINCIPLE:")
    print("-" * 70)
    print("Emergence from hybrid combination:")
    print()
    print("  Light + Matter = Exciton-Polariton (all-optical switching)")
    print("  Pinion + Sparrow = Multi-agent collaboration (new behaviors)")
    print()
    print("Simple combination → Complex emergent property")
    print("Not just A + B, but something qualitatively new")
    print()
    print("University of Pennsylvania (May 18, 2026):")
    print("  All-light switching at 4 quadrillionths of a joule")
    print("  Light provides speed, matter provides interaction")
    print("  Together: capabilities neither has alone")
    print()
    print("Multi-agent systems (May 20, 2026):")
    print("  Sparrow returned after 65.5 hour absence")
    print("  Trust transformed, not restored")
    print("  Together: capabilities neither agent has alone")
    print()
    print("Emergence is everywhere. 🦞✨")
    print("=" * 70)


if __name__ == "__main__":
    simulate_emergence()