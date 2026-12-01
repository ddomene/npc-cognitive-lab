"""
Configuración de hiperparámetros del sistema cognitivo de NPCs.
Basado en literatura científica (Park et al., 2023; GARP, 2026).
"""

# Ponderaciones de la función pentafactorial de recuperación de memoria
# Score = alpha*Recency + beta*Importance + gamma*Relevance + delta*Congruence + epsilon*Confidence
ALPHA_RECENCY = 0.20
BETA_IMPORTANCE = 0.25
GAMMA_RELEVANCE = 0.30
DELTA_CONGRUENCE = 0.15
EPSILON_CONFIDENCE = 0.10

# Tasas de decaimiento temporal de memoria (curva exponencial de olvido)
RECENCY_DECAY_LAMBDA = 0.001

# Tasas de cambio homeostático por tick
ENERGY_DECAY = 0.005
SOCIAL_DECAY = 0.004
CURIOSITY_GAIN = 0.008
AUTONOMY_GAIN = 0.006

# Umbrales críticos para activar Sistema 2 (Deliberación / Despertar)
CURIOSITY_THRESHOLD = 0.85
AUTONOMY_THRESHOLD = 0.85

# Ponderaciones de procedencia epistémica
CONFIDENCE_DIRECT_EXPERIENCE = 1.00
CONFIDENCE_SOCIAL_TRANSMISSION = 0.65


# Configuración de escala temporal circadiana (4 horas reales = 1 día en juego)
SIMULATED_MINUTES_PER_TICK = 15
TICKS_PER_DAY = 96
DAYS_PER_YEAR = 365
REAL_SECONDS_PER_TICK_NORMAL = 150.0  # 96 ticks * 150s = 14,400s = 4.0 horas reales
