"""
Hagen–Poiseuille con Chain of Thought (CoT) paso a paso.
Caso: caída de presión en una tubería horizontal de crudo ligero.

Ley:  Δp = (8 · μ · L · Q) / (π · r⁴)
"""

from __future__ import annotations

from dataclasses import dataclass
from math import pi


# ---------- 1. Datos de entrada (validados) ----------

@dataclass(frozen=True)
class PipeFlow:
    viscosity_pa_s: float   # μ  (dinámica del fluido)
    length_m: float         # L
    radius_m: float         # r
    flow_m3_s: float        # Q  (caudal volumétrico)

    def __post_init__(self) -> None:
        if self.radius_m <= 0:
            raise ValueError("El radio debe ser > 0 (r⁴ en el denominador).")
        if self.viscosity_pa_s <= 0 or self.length_m <= 0 or self.flow_m3_s < 0:
            raise ValueError("Viscosidad y longitud > 0; caudal ≥ 0.")


# ---------- 2. Pasos CoT (pensamiento explícito) ----------

def pressure_drop_steps(flow: PipeFlow) -> list[str]:
    """Devuelve la cadena de razonamiento, paso a paso."""
    mu, L, r, Q = (
        flow.viscosity_pa_s,
        flow.length_m,
        flow.radius_m,
        flow.flow_m3_s,
    )

    lines: list[str] = [
        "Paso 1 — Identificar la ley aplicable:",
        "   Flujo laminar, fluido newtoniano, tubería cilíndrica → Hagen–Poiseuille.",
        "Paso 2 — Plantear la fórmula:",
        "   Δp = (8 · μ · L · Q) / (π · r⁴).",
        f"Paso 3 — Sustituir valores numéricos:",
        f"   Δp = (8 · {mu} · {L} · {Q}) / (π · {r}⁴).",
        f"Paso 4 — Calcular el radio a la cuarta (r⁴ = {r**4:.6e}).",
        "Paso 5 — Multiplicar numerador (8·μ·L·Q).",
        "Paso 6 — Dividir numerador entre (π·r⁴) → Δp en Pascales.",
        "Paso 7 — Convertir a bar (1 bar = 1e5 Pa) para lectura de campo.",
    ]
    return lines


def pressure_drop_pa(flow: PipeFlow) -> float:
    """Cálculo directo (para comparar con los pasos CoT)."""
    mu, L, r, Q = (
        flow.viscosity_pa_s,
        flow.length_m,
        flow.radius_m,
        flow.flow_m3_s,
    )
    return (8.0 * mu * L * Q) / (pi * r**4)


# ---------- 3. Ejecución autocontenida ----------

def main() -> None:
    # Crudo ligero: μ ≈ 5 cP = 5e-3 Pa·s
    pipe = PipeFlow(
        viscosity_pa_s=5e-3,
        length_m=10_000.0,   # 10 km de oleoducto
        radius_m=0.25,       # 8" nominal (radio interno aprox.)
        flow_m3_s=0.05,      # ~50 L/s
    )

    for line in pressure_drop_steps(pipe):
        print(line)

    dp_pa = pressure_drop_pa(pipe)
    dp_bar = dp_pa / 1e5
    print(f"\nResultado Δp = {dp_pa:.2f} Pa  ({dp_bar:.3f} bar)")


if __name__ == "__main__":
    main()