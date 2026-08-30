# 🧪 PhaseForge — Computational Materials Science Toolkit

A Python toolkit for analyzing **binary alloy phase diagrams and phase
transformations** — with an interactive, browser-based UI so it's easy to
use without touching code.

**Developed by Mohib_Pak**

---

## Features

| Feature | Where |
|---|---|
| Automated binary phase-diagram visualization | *Phase Diagram* tab |
| Tie-line construction and phase-region identification | *Tie-Line & Lever Rule* tab |
| Lever-rule phase fraction calculations | *Tie-Line & Lever Rule* tab |
| Alloy composition and temperature analysis | *Tie-Line & Lever Rule* tab |
| Solidification-path visualization | *Solidification Path* tab |
| Cooling-curve simulation | *Cooling Curve* tab |
| Automated computational reports and plots | *Report* tab (one-click HTML report + PNG) |

**Technologies:** Python, NumPy, SciPy, Matplotlib, Streamlit, Plotly

**Built-in alloy presets:** Pb-Sn (solder), Cu-Ag, Al-Si (casting alloy) —
plus a fully custom system builder (set your own melting points, eutectic
point, and solubility limits).

---

## Quick start

```bash
pip install -r requirements.txt
streamlit run app.py
```

This opens the app in your browser automatically at `http://localhost:8501`.
No further setup needed — pick a preset alloy from the sidebar and start
exploring.

### Requirements
- Python 3.9+
- The packages in `requirements.txt` (installed above)

---

## How to use it

1. **Pick a system** in the left sidebar — choose a preset (Pb-Sn, Cu-Ag,
   Al-Si) or select **Custom** and enter your own melting points, eutectic
   temperature/composition, and solid-solubility limits.
2. **Phase Diagram tab** — see the full binary eutectic diagram with shaded
   phase fields (Liquid, α, β, α+L, β+L, α+β). Hover any curve for exact
   values.
3. **Tie-Line & Lever Rule tab** — drag the composition/temperature sliders;
   the phase region, tie line, and phase fractions update live.
4. **Solidification Path tab** — pick a composition and watch the
   liquid/solid composition trajectory and phase-fraction evolution as the
   alloy solidifies under equilibrium (lever-rule) cooling.
5. **Cooling Curve tab** — simulate a T(t) cooling curve; adjust the cooling
   rate and latent-heat ratio to see the liquidus slope-change and (for
   off-eutectic alloys) the eutectic thermal-arrest plateau.
6. **Report tab** — click **Generate Report** to produce a single
   self-contained HTML file bundling the phase diagram, tie-line/lever-rule
   analysis, solidification path, and cooling curve — ready to download and
   share. A standalone PNG of the phase diagram is also available.

---

## Project structure

```
phaseforge/
  __init__.py     # package exports
  core.py         # EutecticPhaseDiagram: liquidus/solidus/solvus curves,
                  #   phase-region classification, tie lines, lever rule
  simulation.py   # solidification-path tracing + SciPy ODE cooling-curve model
  presets.py      # built-in alloy systems (Pb-Sn, Cu-Ag, Al-Si)
  report.py       # Matplotlib plotting + self-contained HTML report builder
app.py            # Streamlit application (the UI)
requirements.txt
README.md
```

You can also use the computational engine directly, without the UI:

```python
from phaseforge.core import EutecticPhaseDiagram
from phaseforge.simulation import trace_solidification_path, simulate_cooling_curve

pd = EutecticPhaseDiagram(
    T_A=327.5, T_B=231.9, T_E=183.0, C_E=61.9,
    C_alpha_E=19.2, C_beta_E=97.5,
    component_A="Pb", component_B="Sn", name="Pb-Sn",
)

region = pd.phase_at(C=30, T=220)          # -> PhaseRegion.ALPHA_LIQUID
tie = pd.tie_line(30, 220)                  # tie-line endpoints
f_alpha, f_liquid = pd.lever_rule(30, tie.c_left, tie.c_right)

path = trace_solidification_path(pd, C0=30)     # equilibrium solidification path
cooling = simulate_cooling_curve(pd, C0=30)      # T(t) cooling curve
```

---

## Modeling notes

- PhaseForge models the standard **binary eutectic** topology: two terminal
  solid-solution phases (α, β), a eutectic invariant reaction, and the six
  classic phase fields (Liquid, α, β, α+Liquid, β+Liquid, α+β).
- Liquidus/solidus curves use closed-form power-law expressions (forward
  *and* inverse), so tie-line construction at any temperature is exact and
  fast — no numerical root-finding needed for the diagram geometry itself.
- The cooling-curve simulation integrates a lumped-parameter thermal model
  with SciPy's `solve_ivp`; latent heat released during solidification is
  modeled as an effective slowdown in cooling rate, and the eutectic
  reaction produces an explicit isothermal arrest — the classic shape seen
  in real cooling-curve analysis.
- Preset alloy parameters (Pb-Sn, Cu-Ag, Al-Si) are **illustrative,
  textbook-level approximations** for demonstration — not measured
  research-grade thermodynamic data.

---

## Future development

- Integration of real thermodynamic databases (CALPHAD-style) for
  research-grade accuracy
- Multicomponent (ternary+) alloy systems
- Machine-learning-based materials property prediction

---

*PhaseForge — Developed by Mohib_Pak*
