"""
PhaseForge — Computational Materials Science Toolkit
======================================================

A Python toolkit for analyzing binary alloy phase diagrams and phase
transformations: automated phase-diagram construction, tie-line and
lever-rule analysis, solidification-path tracing, and cooling-curve
simulation.

Developed by Mohib_Pak.
"""

from .core import EutecticPhaseDiagram, PhaseRegion, TieLine
from .simulation import SolidificationPath, CoolingCurveResult, simulate_cooling_curve

__all__ = [
    "EutecticPhaseDiagram",
    "PhaseRegion",
    "TieLine",
    "SolidificationPath",
    "CoolingCurveResult",
    "simulate_cooling_curve",
]

__version__ = "1.0.0"
__author__ = "Mohib_Pak"
