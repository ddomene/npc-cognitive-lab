"""
Módulo de Estructura Psíquica Compleja (PsycheProfile).
Modela sueños, anhelos existenciales, miedos racionales, fobias irracionales,
valores axiológicos y aversiones que garantizan singularidad a cada NPC.
"""
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Tuple

@dataclass
class PhobiaTrigger:
    """Fobia o miedo irracional específico con detonantes contextuales."""
    name: str
    keywords: List[str]
    reaction_narrative: str
    intensity: float = 0.8  # Impacto en Arousal (+A) y Placer (-P)

@dataclass
class PsycheProfile:
    """Perfil psico-existencial profundo que guía motivaciones y vulnerabilidades."""
    dreams_and_hopes: List[str] = field(default_factory=list)
    rational_fears: List[str] = field(default_factory=list)
    irrational_phobias: List[PhobiaTrigger] = field(default_factory=list)
    passions: List[str] = field(default_factory=list)
    aversiones: List[str] = field(default_factory=list)
    existential_longing: str = "Encontrar un propósito que justifique el paso del tiempo"

    def check_phobia_trigger(self, context_text: str) -> Optional[Tuple[PhobiaTrigger, str]]:
        """Verifica si un estímulo ambiental activa un miedo irracional o fobia traumática."""
        text_lower = context_text.lower()
        for phobia in self.irrational_phobias:
            for kw in phobia.keywords:
                if kw in text_lower:
                    return phobia, f"Detonante fóbico activado por palabra/concepto '{kw}': {phobia.name}"
        return None

    def format_summary(self) -> str:
        lines = []
        lines.append("• SUEÑOS Y ANHELOS VITALES:")
        for d in self.dreams_and_hopes:
            lines.append(f"    ★ {d}")
        lines.append(f"    ★ Anhelo Existencial: {self.existential_longing}")
        lines.append("• MIEDOS RACIONALES:")
        for rf in self.rational_fears:
            lines.append(f"    ⚠ {rf}")
        lines.append("• FOBIAS IRRACIONALES / VULNERABILIDADES PSÍQUICAS:")
        for ph in self.irrational_phobias:
            lines.append(f"    ⚡ {ph.name}: {ph.reaction_narrative}")
        lines.append("• PASIONES Y AVERSIONES TEMÁTICAS:")
        lines.append(f"    ❤ Pasiones: {', '.join(self.passions) if self.passions else 'Ninguna declarada'}")
        lines.append(f"    ✖ Aversiones: {', '.join(self.aversiones) if self.aversiones else 'Ninguna declarada'}")
        return "\n".join(lines)
