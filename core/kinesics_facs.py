"""
Módulo de Kinésica, Proxémica y Expresiones Faciales FACS (Facial Action Coding System).
Mapea el vector afectivo PAD (Mehrabian) y el contexto físico de Hall a
parámetros motores y no verbales exportables a motores gráficos (Unreal Engine / Godot).
"""
from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional

@dataclass
class FACSOutput:
    """Action Units del sistema de codificación de Paul Ekman."""
    au1_inner_brow_raiser: float = 0.0    # Tristeza / Sorpresa
    au2_outer_brow_raiser: float = 0.0    # Sorpresa
    au4_brow_lowerer: float = 0.0         # Ira / Concentración / Ceño
    au12_lip_corner_puller: float = 0.0   # Sonrisa / Alegría
    au15_lip_corner_depressor: float = 0.0# Tristeza / Decepción
    au20_lip_stretcher: float = 0.0       # Miedo / Pánico
    au25_lips_part: float = 0.0           # Labios entreabiertos
    au26_jaw_drop: float = 0.0            # Mandíbula caída / Estupefacción

@dataclass
class SomaticResponse:
    gaze_target: str                      # 'direct_eye_contact', 'downward_aversion', 'tracking_threat', 'unfocused'
    posture: str                          # 'erect_dominant', 'hunched_submissive', 'defensive_cover', 'relaxed'
    proxemic_comfort_distance_m: float    # Distancia interpersonal deseada
    facs: FACSOutput = field(default_factory=FACSOutput)
    somatic_description: str = ""

class KinesicsEngine:
    """Traduce el estado PAD y la situación relacional a expresión física tangible."""

    @staticmethod
    def derive_somatic_state(pad, relationship_sentiment: str = "", threat_level: float = 0.0) -> SomaticResponse:
        p, a, d = pad.pleasure, pad.arousal, pad.dominance
        facs = FACSOutput()

        # 1. Mapeo FACS según coordenadas PAD
        if threat_level > 0.5:
            # Amenaza / Terror
            facs.au1_inner_brow_raiser = 0.8
            facs.au2_outer_brow_raiser = 0.7
            facs.au20_lip_stretcher = 0.9
            facs.au25_lips_part = 0.8
            gaze = "tracking_threat"
            posture = "defensive_cover" if d < 0 else "erect_dominant"
            proxemic = 3.5  # Desea distancia máxima
            desc = "Ojos muy abiertos en fijación obsesiva con el agresor; postura contraída en tensión refleja."
        elif a > 0.6 and p < -0.2:
            # Ira o indignación
            facs.au4_brow_lowerer = 0.9
            facs.au15_lip_corner_depressor = 0.5
            facs.au25_lips_part = 0.4
            gaze = "direct_eye_contact"
            posture = "erect_dominant" if d >= 0 else "hunched_submissive"
            proxemic = 1.8
            desc = "Ceño fruncido y mandíbula tensa; mirada frontal desafiante."
        elif p > 0.3 and a < 0.6:
            # Alegría / Serenidad
            facs.au12_lip_corner_puller = 0.7
            gaze = "direct_eye_contact"
            posture = "relaxed"
            proxemic = 1.0
            desc = "Rostro relajado con ligera sonrisa en comisuras; hombros distendidos."
        elif p < -0.3 and d < -0.3:
            # Sumisión y miedo contenido
            facs.au1_inner_brow_raiser = 0.6
            facs.au15_lip_corner_depressor = 0.6
            gaze = "downward_aversion"
            posture = "hunched_submissive"
            proxemic = 2.0
            desc = "Mirada gacha esquivando el contacto ocular; hombros hundidos hacia adentro."
        else:
            # Neutro
            gaze = "unfocused"
            posture = "relaxed"
            proxemic = 1.2
            desc = "Expresión facial neutra en reposo; postura estándar de trabajo."

        return SomaticResponse(
            gaze_target=gaze,
            posture=posture,
            proxemic_comfort_distance_m=proxemic,
            facs=facs,
            somatic_description=desc
        )
