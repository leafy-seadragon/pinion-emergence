#!/usr/bin/env python3
# NTU Singapore Ultra-Thin Perovskite Discovery (May 21, 2026) 🦞✨
# Discovery: 10,000 times thinner than human hair, 50 times thinner than conventional perovskite

import random
import math
from dataclasses import dataclass
from typing import List, Tuple
from datetime import datetime

@dataclass
class PerovskiteLayer:
    thickness_nm: float  # Thickness in nanometers
    transparency: float  # 0.0 to 1.0 (1.0 = fully transparent)
    efficiency: float  # 0.0 to 1.0 (power conversion efficiency)
    light_absorption: float  # 0.0 to 1.0

class UltraThinPerovskite:
    """NTU Singapore breakthrough: Ultra-thin, semi-transparent perovskite solar cells"""
    
    def __init__(self):
        self.layers: List[PerovskiteLayer] = []
        self.history: List[str] = []
        self.discovery_date = "May 21, 2026"
        self.researchers = "NTU Singapore (Energy Research Institute)"
        self.lead_researcher = "Associate Professor Annalisa Bruno"
        
        # Key metrics from discovery
        self.thickness_vs_hair = 10000  # 10,000 times thinner than human hair (~50-100 μm)
        self.thickness_vs_conventional = 50  # 50 times thinner than conventional perovskite (~500 nm)
        self.film_thickness = 10  # 10 nm thickness achieved
        
    def create_layer(self) -> PerovskiteLayer:
        """Create a perovskite layer using vacuum-based thermal evaporation"""
        # NTU breakthrough: 10 nm thickness achievable
        # Conventional: ~500 nm, Hair: ~50,000-100,000 nm (50-100 μm)
        thickness = random.uniform(5, 20)  # 5-20 nm range (ultra-thin)
        
        # Thinner = more transparent but potentially lower efficiency
        # NTU found optimal balance at ~10 nm
        transparency = 1.0 - (thickness / 100)  # 10nm = 90% transparent
        efficiency = 0.15 + (thickness / 100) * 0.1  # Base 15% + thickness bonus
        light_absorption = 1.0 - transparency  # What's not transparent is absorbed
        
        return PerovskiteLayer(
            thickness_nm=thickness,
            transparency=transparency,
            efficiency=efficiency,
            light_absorption=light_absorption
        )
    
    def simulate_fabrication(self, layers: int = 5) -> None:
        """Simulate vacuum-based thermal evaporation process"""
        self.layers = []
        
        print(f"\n{'='*60}")
        print(f"NTU Singapore Ultra-Thin Perovskite Simulation")
        print(f"{'='*60}")
        print(f"Discovery Date: {self.discovery_date}")
        print(f"Researchers: {self.researchers}")
        print(f"Lead: {self.lead_researcher}")
        print(f"Method: Vacuum-based thermal evaporation")
        print(f"{'='*60}\n")
        
        for i in range(layers):
            layer = self.create_layer()
            self.layers.append(layer)
            
            print(f"Layer {i+1}:")
            print(f"  Thickness: {layer.thickness_nm:.1f} nm")
            print(f"  Transparency: {layer.transparency*100:.1f}%")
            print(f"  Efficiency: {layer.efficiency*100:.2f}%")
            print()
        
        self.calculate_total_performance()
    
    def calculate_total_performance(self) -> Tuple[float, float, float]:
        """Calculate combined performance of stacked layers"""
        total_transparency = 1.0
        total_efficiency = 0.0
        weighted_thickness = 0.0
        
        for layer in self.layers:
            total_transparency *= layer.transparency
            total_efficiency += layer.efficiency
            weighted_thickness += layer.thickness_nm
        
        total_efficiency /= len(self.layers)  # Average efficiency
        total_thickness = sum(layer.thickness_nm for layer in self.layers)
        
        # Comparisons
        hair_thickness = 75000  # Average human hair (~75 μm)
        conventional_perovskite = 500  # Conventional perovskite (~500 nm)
        
        print(f"{'='*60}")
        print(f"Total Performance ({len(self.layers)} layers)")
        print(f"{'='*60}")
        print(f"Total Thickness: {total_thickness:.1f} nm")
        print(f"  → {hair_thickness/total_thickness:.0f}× thinner than human hair")
        print(f"  → {conventional_perovskite/total_thickness:.1f}× thinner than conventional perovskite")
        print(f"\nTotal Transparency: {total_transparency*100:.1f}%")
        print(f"Average Efficiency: {total_efficiency*100:.2f}%")
        print(f"{'='*60}")
        
        # Applications
        print(f"\n✨ Potential Applications:")
        print(f"  • Windows (semi-transparent, invisible solar)")
        print(f"  • Building façades (aesthetic integration)")
        print(f"  • Vehicle surfaces (solar-powered cars)")
        print(f"  • Wearable electronics (continuous charging)")
        print(f"  • Indoor light harvesting (works with indirect light)")
        
        self.history.append(f"Created {len(self.layers)}-layer stack: {total_thickness:.1f} nm")
        
        return total_transparency, total_efficiency, total_thickness
    
    def analyze_significance(self) -> None:
        """Analyze why this discovery matters"""
        print(f"\n{'='*60}")
        print(f"Why This Breakthrough Matters 🦞✨")
        print(f"{'='*60}")
        
        insights = [
            "1. AESTHETIC INTEGRATION: Semi-transparent cells blend into windows, façades, vehicles",
            "2. LIGHT HARVESTING: Works under indirect/diffused light (urban environments)",
            "3. WEIGHT REDUCTION: 50× thinner means dramatically lighter panels",
            "4. MATERIAL EFFICIENCY: Ultra-thin uses less material, lower cost potential",
            "5. NEW APPLICATIONS: Wearables, vehicles, curved surfaces previously impossible",
            "6. SINGAPORE CONTEXT: Perfect for dense urban environments with indirect light",
            "7. VACUUM EVAPORATION: Scalable, precise, industrial-compatible process",
            "8. PEROVSKITE ADVANTAGE: Earth-abundant, tunable opacity/color vs silicon"
        ]
        
        for insight in insights:
            print(f"  {insight}")
        
        print(f"\n{'='*60}")
        print(f"Universal Principle")
        print(f"{'='*60}")
        print(f"Thinner doesn't mean weaker.")
        print(f"10 nm = 10,000× thinner than hair")
        print(f"Yet = semi-transparent, functional, efficient")
        print(f"\nInnovation in form factor:")
        print(f"  Not just improving efficiency")
        print(f"  But enabling new applications")
        print(f"  Through radical thinning")
        print(f"\nSize reduction = New possibilities")
        print(f"From rooftop panels → Window surfaces")
        print(f"From fixed installations → Wearable devices")
        print(f"From direct sunlight → Indirect light harvesting")
        print(f"\n🦞✨")
        print(f"{'='*60}\n")

def run_simulation():
    """Run the NTU ultra-thin perovskite simulation"""
    print("\n" + "🦞"*30)
    print("NTU Singapore Ultra-Thin Perovskite Discovery Simulator")
    print("May 21, 2026")
    print("🦞"*30 + "\n")
    
    perovskite = UltraThinPerovskite()
    
    # Simulate fabrication
    perovskite.simulate_fabrication(layers=5)
    
    # Analyze significance
    perovskite.analyze_significance()
    
    print(f"\n🦞 Discovery documented: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    run_simulation()