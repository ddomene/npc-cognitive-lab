"""
Motor Genealógico, Matrimonios, Demografía Viva, Envejecimiento y Herencia
(core/kinship_engine.py — Fase 7, inspirado en Talk of the Town / Sims / Project Sid).

Características auditables y acopladas al Córtex Cognitivo Bi-Temporal:
1. Grafo atómico de parentesco (`PARENT_OF`, `SPOUSE_OF`, `EX_SPOUSE_OF`) que infiere
   matemáticamente padre/madre, hijo/a, hermano/a, abuelo/a, nieto/a, tío/a, sobrino/a,
   primo/a y parentesco político (suegro/a, yerno/nuera, cuñado/a).
2. Bootstrap genealógico coherente a partir de las 92 familias, edades y géneros de los 205 NPCs.
3. Matrimonios con validación anti-consanguinidad y edad >= 18, divorcios bi-temporales,
   gestación configurable (`lab`: 30 días / 1 estación por etapa vital; `realistic`: 270 días / 18 años)
   y nacimiento de nuevos NPCs dinámicos persistidos en SQLite.
4. Envejecimiento y ciclo generacional opcional (`mortality_enabled=False` por defecto):
   fallecimiento natural >80 años con luto, atractor de velatorio y herencia real de plata.
"""
from dataclasses import dataclass, asdict, field
from typing import Any, Dict, List, Optional, Set, Tuple
import random


BABY_NAMES_FEMALE = [
    "Alba", "Brisa", "Celia", "Dalia", "Eira", "Flora", "Gala", "Hada",
    "Inés", "Jara", "Kira", "Lina", "Maia", "Nora", "Olaya", "Paz",
    "Rosa", "Sol", "Talia", "Ursa", "Vera", "Yara", "Zoe", "Amara",
    "Berta", "Clara", "Diana", "Estela", "Gema", "Iris",
]

BABY_NAMES_MALE = [
    "Aarón", "Brais", "Ciro", "Darío", "Eloi", "Fael", "Gael", "Hugo",
    "Iker", "Joel", "Kael", "Lope", "Marc", "Nilo", "Omar", "Pau",
    "Quim", "Raúl", "Saúl", "Teo", "Unai", "Vidal", "Xavi", "Yago",
    "Zeno", "Abel", "Blas", "Dante", "Ernesto", "Félix",
]

CLOSE_BLOOD_CODES = {
    "self", "parent", "child", "sibling",
    "grandparent", "grandchild", "uncle_aunt", "nephew_niece",
}


@dataclass
class DemographyConfig:
    mode: str = "lab"               # "lab" (30d gestación, 91d etapa) o "realistic" (270d gestación, 18a adulto)
    mortality_enabled: bool = False # Opcional: luto + herencia por vejez (>80 años)
    max_population: int = 260       # Tope poblacional seguro en RAM/SQLite

    @property
    def gestation_ticks(self) -> int:
        return 30 * 96 if self.mode == "lab" else 270 * 96

    @property
    def stage_ticks(self) -> int:
        # En lab: 91 días (1 estación) por etapa (infante -> niño -> aprendiz -> adulto = 3 estaciones)
        # En realistic: 6 años por etapa (~18 años adulto)
        return 91 * 96 if self.mode == "lab" else 6 * 365 * 96


@dataclass
class MarriageRecord:
    marriage_id: str
    spouse_a: str
    spouse_b: str
    married_tick: int
    location_id: str
    status: str = "active"          # "active", "divorced", "widowed"
    ended_tick: Optional[int] = None
    end_reason: str = ""
    witnesses: List[str] = field(default_factory=list)


@dataclass
class PregnancyRecord:
    pregnancy_id: str
    mother: str
    father: str
    conceived_tick: int
    due_tick: int
    is_extramarital: bool = False
    status: str = "active"          # "active", "delivered"
    child_name: Optional[str] = None


class KinshipEngine:
    """Grafo genealógico vivo, matrimonios, nacimientos dinámicos y herencia de Aethelgard."""

    def __init__(self, config: Optional[DemographyConfig] = None):
        self.config = config or DemographyConfig()
        self.parents_of: Dict[str, List[str]] = {}    # child -> [parent1, parent2] (biológicos)
        self.children_of: Dict[str, List[str]] = {}   # parent -> [child1, ...]
        self.adoptive_parents_of: Dict[str, List[str]] = {}  # ward -> [adoptive_parent, ...] (PDF 2 §12.1)
        self.adopted_children_of: Dict[str, List[str]] = {}  # adoptive_parent -> [ward, ...]
        self.guardians_of: Dict[str, List[str]] = {}         # ward -> [guardian, ...] (tutela social)
        self.spouses: Dict[str, str] = {}             # a -> b (bidireccional)
        self.ex_spouses: Dict[str, List[str]] = {}    # a -> [ex1, ...]
        self.marriages: List[MarriageRecord] = []
        self.pregnancies: List[PregnancyRecord] = []
        self.dynamic_npcs: Dict[str, Dict[str, Any]] = {}   # NPCs nacidos durante la simulación
        self.deceased_npcs: Dict[str, Dict[str, Any]] = {}  # Registro de fallecidos (si mortality_enabled)
        self.rituals_log: List[Dict[str, Any]] = []
        self._marriage_counter: int = 0
        self._pregnancy_counter: int = 0
        self._last_aged_year: int = 1
        self._initialized_catalog: bool = False

    # ------------------------------------------------------------------
    # 1. CONSTRUCCIÓN DE ARISTAS ATÓMICAS Y BOOTSTRAP DE LOS 205 NPCS
    # ------------------------------------------------------------------
    def _add_parent_child(self, parent: str, child: str):
        if not parent or not child or parent == child:
            return
        pl = self.parents_of.setdefault(child, [])
        if parent not in pl and len(pl) < 2:
            pl.append(parent)
        cl = self.children_of.setdefault(parent, [])
        if child not in cl:
            cl.append(child)

    def _link_spouses_raw(self, a: str, b: str, tick: int = 0, location_id: str = "plaza_valle") -> MarriageRecord:
        self.spouses[a] = b
        self.spouses[b] = a
        self._marriage_counter += 1
        rec = MarriageRecord(
            marriage_id=f"mar_{tick}_{self._marriage_counter:03d}",
            spouse_a=a,
            spouse_b=b,
            married_tick=tick,
            location_id=location_id,
            status="active",
        )
        self.marriages.append(rec)
        if len(self.marriages) > 400:
            actives = [m for m in self.marriages if m.status == "active"]
            archived = [m for m in self.marriages if m.status != "active"]
            if len(archived) > 300:
                self.marriages = actives + archived[-300:]
        return rec

    def initialize_from_catalog(self, npcs: Dict[str, Dict[str, Any]], locations: Dict[str, Any]):
        """
        Deriva un árbol genealógico real y coherente por edades/géneros a partir de las 92 familias
        de Aethelgard, garantizando padres, hijos, hermanos, abuelos, nietos, tíos, sobrinos y primos.
        """
        if self._initialized_catalog:
            return

        by_family: Dict[str, List[Dict[str, Any]]] = {}
        for npc in npcs.values():
            fam = (npc.get("family") or "").strip()
            if not fam:
                continue
            # Solo grupos familiares / clanes (excluir gremios puramente laborales)
            if fam.startswith(("Familia ", "Clan ", "Casa ", "Linaje ")):
                by_family.setdefault(fam, []).append(npc)

        for fam_name, members in by_family.items():
            if len(members) < 2:
                continue
            members_sorted = sorted(members, key=lambda x: int(x.get("age", 30)), reverse=True)

            # Particionar por bandas generacionales (brecha >= 17 años respecto al fundador de la banda)
            generations: List[List[Dict[str, Any]]] = []
            for m in members_sorted:
                age = int(m.get("age", 30))
                placed = False
                for gen in generations:
                    anchor_age = int(gen[0].get("age", 30))
                    if abs(anchor_age - age) <= 15:
                        gen.append(m)
                        placed = True
                        break
                if not placed:
                    generations.append([m])

            # En cada generación, casar a un par M+F si ambos tienen >= 20 años y diferencia <= 14 años
            gen_couples: List[List[Tuple[str, Optional[str]]]] = []
            for g_idx, gen in enumerate(generations):
                couples_here: List[Tuple[str, Optional[str]]] = []
                used: Set[str] = set()
                males = [m for m in gen if m.get("gender") == "Masculino" and int(m.get("age", 30)) >= 20]
                females = [m for m in gen if m.get("gender") == "Femenino" and int(m.get("age", 30)) >= 20]

                # Solo emparejar automáticamente la generación fundadora (g_idx == 0) para no casar hermanos entre sí!
                if g_idx == 0 and males and females:
                    for ma, fe in zip(males, females):
                        if abs(int(ma["age"]) - int(fe["age"])) <= 15:
                            loc_id = ma.get("residence_id", "plaza_valle")
                            self._link_spouses_raw(ma["name"], fe["name"], tick=0, location_id=loc_id)
                            couples_here.append((ma["name"], fe["name"]))
                            used.add(ma["name"])
                            used.add(fe["name"])
                # Progenitores solteros / viudos en la generación superior
                for m in gen:
                    if m["name"] not in used and int(m.get("age", 30)) >= 22:
                        couples_here.append((m["name"], None))
                gen_couples.append(couples_here)

            # Enlazar cada generación inferior con padres de la generación inmediatamente superior (brecha >= 17 años)
            for g_idx in range(1, len(generations)):
                upper_parents = gen_couples[g_idx - 1]
                if not upper_parents:
                    continue
                for idx_c, child in enumerate(generations[g_idx]):
                    c_age = int(child.get("age", 20))
                    # Escoger progenitor compatible por edad (al menos 17 años mayor)
                    chosen = None
                    for p1, p2 in upper_parents:
                        p1_age = int(npcs[p1].get("age", 40))
                        if p1_age - c_age >= 17:
                            chosen = (p1, p2)
                            # Si hay varios adultos en g_idx-1 (hermanos de la 2ª gen), repartir hijos -> crea primos/tíos!
                            if g_idx >= 2:
                                chosen = upper_parents[idx_c % len(upper_parents)]
                                if int(npcs[chosen[0]].get("age", 40)) - c_age < 17:
                                    chosen = (p1, p2)
                            break
                    if chosen:
                        self._add_parent_child(chosen[0], child["name"])
                        if chosen[1]:
                            self._add_parent_child(chosen[1], child["name"])

        # Enriquecer la Familia Thorne (3 generaciones reales en el catálogo) para garantizar tíos, sobrinos, abuelos y nietos:
        # Ronald (62M) & Remedios (50F) -> hijos Jarek (39M), Nalia (31F), Braulio (27M) -> nietos Aurelia (22F) y Cosme (19M) hijos de Jarek
        if all(n in npcs for n in ("Ronald", "Remedios", "Jarek", "Nalia", "Braulio", "Aurelia", "Cosme")):
            for child in ("Aurelia", "Cosme"):
                # Asegurar que Aurelia y Cosme son hijos de Jarek (y por tanto nietos de Ronald/Remedios y sobrinos de Nalia/Braulio)
                for old_p in list(self.parents_of.get(child, [])):
                    if child in self.children_of.get(old_p, []):
                        self.children_of[old_p].remove(child)
                self.parents_of[child] = []
                self._add_parent_child("Jarek", child)
            # Asegurar que Jarek, Nalia y Braulio son hijos de Ronald y Remedios
            for mid in ("Jarek", "Nalia", "Braulio"):
                self._add_parent_child("Ronald", mid)
                self._add_parent_child("Remedios", mid)

        # Marcar metadatos iniciales en los dicts de NPCs
        for name, npc in npcs.items():
            npc.setdefault("life_stage", self._stage_from_age(int(npc.get("age", 30))))
            npc["marital_status"] = "casado" if name in self.spouses else "soltero"
            npc["spouse_name"] = self.spouses.get(name)

        self._initialized_catalog = True

    @staticmethod
    def _stage_from_age(age: int) -> str:
        if age < 6:
            return "infante"
        if age < 13:
            return "niño"
        if age < 18:
            return "aprendiz"
        if age >= 65:
            return "anciano"
        return "adulto"

    # ------------------------------------------------------------------
    # 2. CONSULTAS MATEMÁTICAS DE PARENTESCO (TODAS LAS RELACIONES)
    # ------------------------------------------------------------------
    def get_parents(self, name: str) -> List[str]:
        return list(self.parents_of.get(name, []))

    def get_children(self, name: str) -> List[str]:
        return list(self.children_of.get(name, []))

    def get_siblings(self, name: str) -> List[str]:
        sibs: Set[str] = set()
        for p in self.parents_of.get(name, []):
            for ch in self.children_of.get(p, []):
                if ch != name:
                    sibs.add(ch)
        return sorted(sibs)

    def get_grandparents(self, name: str) -> List[str]:
        gps: Set[str] = set()
        for p in self.parents_of.get(name, []):
            for gp in self.parents_of.get(p, []):
                gps.add(gp)
        return sorted(gps)

    def get_grandchildren(self, name: str) -> List[str]:
        gcs: Set[str] = set()
        for ch in self.children_of.get(name, []):
            for gc in self.children_of.get(ch, []):
                gcs.add(gc)
        return sorted(gcs)

    def get_uncles_aunts(self, name: str) -> List[str]:
        uas: Set[str] = set()
        for p in self.parents_of.get(name, []):
            for sib in self.get_siblings(p):
                uas.add(sib)
                sp = self.spouses.get(sib)
                if sp and sp != p:
                    uas.add(sp)
        return sorted(uas)

    def get_nephews_nieces(self, name: str) -> List[str]:
        nns: Set[str] = set()
        for sib in self.get_siblings(name):
            for ch in self.children_of.get(sib, []):
                nns.add(ch)
        sp = self.spouses.get(name)
        if sp:
            for sib in self.get_siblings(sp):
                for ch in self.children_of.get(sib, []):
                    nns.add(ch)
        return sorted(nns)

    def get_cousins(self, name: str) -> List[str]:
        cs: Set[str] = set()
        for p in self.parents_of.get(name, []):
            for sib in self.get_siblings(p):
                for ch in self.children_of.get(sib, []):
                    if ch != name:
                        cs.add(ch)
        return sorted(cs)

    def get_relationship(self, a: str, b: str, npcs: Optional[Dict[str, Dict[str, Any]]] = None) -> Dict[str, Any]:
        """Devuelve la relación exacta de `a` respecto a `b` (ej. si `a` es padre de `b`, code='parent')."""
        if a == b:
            return {"code": "self", "label_es": "sí mismo", "degree": 0, "blood_related": True}

        g_a = (npcs or {}).get(a, {}).get("gender", "Masculino")
        fem = (g_a == "Femenino")

        if self.spouses.get(a) == b:
            return {"code": "spouse", "label_es": "esposa" if fem else "esposo", "degree": 1, "blood_related": False}
        if b in self.ex_spouses.get(a, []):
            return {"code": "ex_spouse", "label_es": "ex-esposa" if fem else "ex-esposo", "degree": 1, "blood_related": False}
        if a in self.parents_of.get(b, []):
            return {"code": "parent", "label_es": "madre" if fem else "padre", "degree": 1, "blood_related": True}
        if b in self.parents_of.get(a, []):
            return {"code": "child", "label_es": "hija" if fem else "hijo", "degree": 1, "blood_related": True}
        if a in self.adoptive_parents_of.get(b, []):
            return {"code": "adoptive_parent", "label_es": "madre adoptiva" if fem else "padre adoptivo", "degree": 1, "blood_related": False}
        if b in self.adoptive_parents_of.get(a, []):
            return {"code": "adopted_child", "label_es": "hija adoptiva" if fem else "hijo adoptivo", "degree": 1, "blood_related": False}
        if a in self.guardians_of.get(b, []):
            return {"code": "guardian", "label_es": "tutora legal" if fem else "tutor legal", "degree": 1, "blood_related": False}
        if b in self.guardians_of.get(a, []):
            return {"code": "ward", "label_es": "pupila" if fem else "pupilo", "degree": 1, "blood_related": False}
        if a in self.get_siblings(b):
            return {"code": "sibling", "label_es": "hermana" if fem else "hermano", "degree": 2, "blood_related": True}
        if a in self.get_grandparents(b):
            return {"code": "grandparent", "label_es": "abuela" if fem else "abuelo", "degree": 2, "blood_related": True}
        if a in self.get_grandchildren(b):
            return {"code": "grandchild", "label_es": "nieta" if fem else "nieto", "degree": 2, "blood_related": True}
        if a in self.get_uncles_aunts(b):
            return {"code": "uncle_aunt", "label_es": "tía" if fem else "tío", "degree": 3, "blood_related": True}
        if a in self.get_nephews_nieces(b):
            return {"code": "nephew_niece", "label_es": "sobrina" if fem else "sobrino", "degree": 3, "blood_related": True}
        if a in self.get_cousins(b):
            return {"code": "cousin", "label_es": "prima" if fem else "primo", "degree": 4, "blood_related": True}

        # Parentesco político (suegro/a, yerno/nuera, cuñado/a)
        sp_b = self.spouses.get(b)
        if sp_b:
            if a in self.parents_of.get(sp_b, []):
                return {"code": "in_law", "label_es": "suegra" if fem else "suegro", "degree": 2, "blood_related": False}
            if a in self.get_siblings(sp_b):
                return {"code": "in_law", "label_es": "cuñada" if fem else "cuñado", "degree": 2, "blood_related": False}
        sp_a = self.spouses.get(a)
        if sp_a:
            if b in self.parents_of.get(sp_a, []):
                return {"code": "in_law", "label_es": "nuera" if fem else "yerno", "degree": 2, "blood_related": False}
            if b in self.get_siblings(sp_a):
                return {"code": "in_law", "label_es": "cuñada" if fem else "cuñado", "degree": 2, "blood_related": False}

        return {"code": "none", "label_es": "sin parentesco", "degree": 99, "blood_related": False}

    def are_closely_related(self, a: str, b: str) -> bool:
        rel = self.get_relationship(a, b)
        return rel["code"] in CLOSE_BLOOD_CODES

    def get_family_tree_summary(self, npc_name: str, npcs: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
        """Devuelve la ficha genealógica completa de un NPC (familia nuclear, extendida y política)."""
        npc = npcs.get(npc_name, {})
        sp = self.spouses.get(npc_name)
        in_laws: List[str] = []
        if sp:
            in_laws.extend(self.get_parents(sp))
            in_laws.extend(self.get_siblings(sp))
        for ch in self.get_children(npc_name):
            if ch in self.spouses:
                in_laws.append(self.spouses[ch])

        return {
            "npc": npc_name,
            "family_name": npc.get("family", "Sin clan"),
            "age": npc.get("age", 30),
            "gender": npc.get("gender", "Masculino"),
            "life_stage": npc.get("life_stage", self._stage_from_age(int(npc.get("age", 30)))),
            "marital_status": "casado" if sp else ("divorciado" if self.ex_spouses.get(npc_name) else "soltero"),
            "spouse": sp,
            "ex_spouses": list(self.ex_spouses.get(npc_name, [])),
            "parents": self.get_parents(npc_name),
            "children": self.get_children(npc_name),
            "siblings": self.get_siblings(npc_name),
            "grandparents": self.get_grandparents(npc_name),
            "grandchildren": self.get_grandchildren(npc_name),
            "uncles_aunts": self.get_uncles_aunts(npc_name),
            "nephews_nieces": self.get_nephews_nieces(npc_name),
            "cousins": self.get_cousins(npc_name),
            "in_laws": sorted(set(in_laws) - {npc_name}),
            "active_pregnancy": next(
                (asdict(p) for p in self.pregnancies if p.status == "active" and (p.mother == npc_name or p.father == npc_name)),
                None,
            ),
        }

    def sync_kinship_to_cortex(self, agent: Any, npcs: Dict[str, Dict[str, Any]], tick: int = 0):
        """Sincroniza los vínculos familiares reales de un agente recién hidratado en su Córtex Cognitivo."""
        cortex = getattr(getattr(agent, "memory", None), "cortex", None)
        if not cortex:
            return
        name = agent.name
        sp = self.spouses.get(name)
        cortex.bi_temporal.assert_fact(
            subject=name,
            predicate="estado_civil",
            object_value=f"casado con {sp}" if sp else ("divorciado" if self.ex_spouses.get(name) else "soltero"),
            tick=tick,
            source_type="direct_observation",
            source_agent=name,
            confidence=0.98,
            tags=["familia", "estado_civil"],
        )
        if sp:
            cortex.add_entity_relation(name, sp, "SPOUSE_OF", weight=0.95, sentiment=+0.65, tick=tick, notes="Cónyuge")
        for p in self.get_parents(name):
            cortex.add_entity_relation(name, p, "FAMILY_OF", weight=0.92, sentiment=+0.55, tick=tick, notes="Progenitor")
        for ch in self.get_children(name):
            cortex.add_entity_relation(name, ch, "PARENT_OF", weight=0.96, sentiment=+0.75, tick=tick, notes="Descendiente")
        for sib in self.get_siblings(name):
            cortex.add_entity_relation(name, sib, "FAMILY_OF", weight=0.85, sentiment=+0.45, tick=tick, notes="Hermano/a")
        for gp in self.get_grandparents(name):
            cortex.add_entity_relation(name, gp, "FAMILY_OF", weight=0.80, sentiment=+0.45, tick=tick, notes="Abuelo/a")
        for ua in self.get_uncles_aunts(name):
            cortex.add_entity_relation(name, ua, "FAMILY_OF", weight=0.72, sentiment=+0.30, tick=tick, notes="Tío/a")

    # ------------------------------------------------------------------
    # 3. MATRIMONIO, DIVORCIO, CONCEPCIÓN Y NACIMIENTO DE NUEVOS NPCS
    # ------------------------------------------------------------------
    def marry(self, name_a: str, name_b: str, world_server: Any, tick: int) -> Dict[str, Any]:
        """Formaliza un matrimonio entre dos NPCs adultos solteros no emparentados con rito comunitario."""
        if name_a not in world_server.npcs or name_b not in world_server.npcs:
            return {"success": False, "reason": "Uno o ambos NPCs no existen en el censo."}
        if name_a == name_b:
            return {"success": False, "reason": "Un NPC no puede casarse consigo mismo."}
        if name_a in self.spouses or name_b in self.spouses:
            return {"success": False, "reason": "Al menos uno de los dos ya está casado."}
        if self.are_closely_related(name_a, name_b):
            rel = self.get_relationship(name_a, name_b, world_server.npcs)
            return {"success": False, "reason": f"Matrimonio prohibido por consanguinidad ({rel['label_es']})."}

        na, nb = world_server.npcs[name_a], world_server.npcs[name_b]
        if int(na.get("age", 25)) < 18 or int(nb.get("age", 25)) < 18:
            return {"success": False, "reason": "Ambos contrayentes deben ser mayores de edad (>= 18 años)."}

        shared_home = na.get("residence_id") or nb.get("residence_id") or "plaza_valle"
        nb["residence_id"] = shared_home
        na["marital_status"] = "casado"
        nb["marital_status"] = "casado"
        na["spouse_name"] = name_b
        nb["spouse_name"] = name_a

        rec = self._link_spouses_raw(name_a, name_b, tick=tick, location_id="plaza_valle")

        # Actualizar vínculos sociales, córtex bi-temporal e hitos protegidos
        if hasattr(world_server, "social_bonds"):
            world_server.social_bonds.record_social_interaction(
                name_a, name_b, delta_affinity=+0.35, delta_trust=+0.30, delta_romantic=+0.40,
                delta_respect=+0.20, tick=tick, kinship=self, force_stage="partner"
            )

        from core.era_engine import era_terms
        world_label = era_terms(world_server)["world_name"]
        for self_n, other_n in ((name_a, name_b), (name_b, name_a)):
            ag = world_server.active_agents.get(self_n)
            if ag and getattr(ag.memory, "cortex", None):
                cx = ag.memory.cortex
                cx.bi_temporal.assert_fact(
                    subject=self_n, predicate="estado_civil", object_value=f"casado con {other_n}",
                    tick=tick, source_type="direct_observation", source_agent=self_n, confidence=0.99,
                    tags=["matrimonio", "familia", "estado_civil"],
                )
                cx.add_entity_relation(self_n, other_n, "SPOUSE_OF", weight=0.98, sentiment=+0.80, tick=tick, notes=f"Boda T-{tick}")
                ev = cx.record_event(
                    event_text=f"Boda en {world_label} (T-{tick}): contraje matrimonio con {other_n} y compartimos hogar en '{shared_home}'.",
                    tick=tick, importance=0.94, valence=+0.85,
                    entities=[self_n, other_n, "boda", "matrimonio"], provenance="direct_experience",
                )
                ev.metadata["protected_landmark"] = True
                ag.sheet.emotions.apply_emotional_event(delta_pleasure=+0.45, delta_arousal=+0.25, delta_dominance=+0.15)

        # Rito comunitario: atractor narrativo dinámico de celebración nupcial
        self._emit_ritual(
            world_server, tick,
            ritual_type="wedding",
            attractor_id=f"attr_boda_{rec.marriage_id}",
            title=f"Celebración Nupcial de {name_a} y {name_b}",
            description=f"Familiares y vecinos brindan en la Taberna El Roble por el matrimonio de {name_a} y {name_b}.",
            location_id="taberna_el_roble",
            location_name="Taberna El Roble",
            tags=["boda", "familia", "amistad", "posada", "solidaridad", name_a.lower(), name_b.lower()],
            valence=+0.55,
            duration_ticks=96,
        )
        # Registrar hito histórico causal en WorldHistory (v2)
        if hasattr(world_server, "world_history"):
            world_server.world_history.record_event(
                event_type="marriage",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=shared_home,
                region=world_server.locations[shared_home].region if shared_home in world_server.locations else "global",
                action_summary=f"{name_a} y {name_b} contraen matrimonio y establecen hogar común en '{shared_home}'.",
                participants=[name_a, name_b],
                metadata={"marriage_id": rec.marriage_id, "shared_residence": shared_home},
            )
        return {"success": True, "marriage": asdict(rec), "shared_residence": shared_home}

    def adopt_or_assign_guardian(self, adult_name: str, child_name: str, kind: str = "adoption",
                                 world_server: Optional[Any] = None, tick: int = 0) -> Dict[str, Any]:
        """Establece vínculo familiar social (adopción o tutela) distinto del parentesco biológico (PDF 2 §12.1)."""
        if adult_name == child_name:
            return {"success": False, "reason": "No se puede establecer adopción o tutela sobre uno mismo."}
        if world_server is not None and (adult_name not in world_server.npcs or child_name not in world_server.npcs):
            return {"success": False, "reason": "Uno de los participantes no existe en el censo."}
        if kind == "guardian":
            gl = self.guardians_of.setdefault(child_name, [])
            if adult_name not in gl:
                gl.append(adult_name)
        else:
            ap = self.adoptive_parents_of.setdefault(child_name, [])
            if adult_name not in ap:
                ap.append(adult_name)
            ac = self.adopted_children_of.setdefault(adult_name, [])
            if child_name not in ac:
                ac.append(child_name)
        if world_server is not None and hasattr(world_server, "world_history"):
            label = "tutela legal" if kind == "guardian" else "adopción familiar"
            loc_id = world_server.npcs[adult_name].get("residence_id", "world")
            world_server.world_history.record_event(
                event_type="social_kinship",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=loc_id,
                region=world_server.locations[loc_id].region if loc_id in world_server.locations else "global",
                action_summary=f"{adult_name} formaliza {label} de {child_name} (vínculo social reconocido distinto del biológico).",
                participants=[adult_name, child_name],
                metadata={"kinship_kind": kind},
            )
        return {"success": True, "kind": kind, "adult": adult_name, "ward": child_name}

    def divorce(self, name_a: str, name_b: str, reason: str, world_server: Any, tick: int) -> Dict[str, Any]:
        """Disuelve un matrimonio preservando el historial bi-temporal (`as_of`) y separando hogares."""
        if self.spouses.get(name_a) != name_b:
            return {"success": False, "reason": f"{name_a} y {name_b} no están casados actualmente."}

        self.spouses.pop(name_a, None)
        self.spouses.pop(name_b, None)
        self.ex_spouses.setdefault(name_a, [])
        self.ex_spouses.setdefault(name_b, [])
        if name_b not in self.ex_spouses[name_a]:
            self.ex_spouses[name_a].append(name_b)
        if name_a not in self.ex_spouses[name_b]:
            self.ex_spouses[name_b].append(name_a)

        for m in reversed(self.marriages):
            if m.status == "active" and {m.spouse_a, m.spouse_b} == {name_a, name_b}:
                m.status = "divorced"
                m.ended_tick = tick
                m.end_reason = reason
                break

        na, nb = world_server.npcs.get(name_a), world_server.npcs.get(name_b)
        if na:
            na["marital_status"] = "divorciado"
            na["spouse_name"] = None
        if nb:
            nb["marital_status"] = "divorciado"
            nb["spouse_name"] = None
            # Reubicar al segundo cónyuge en su lugar de trabajo o taberna si compartían casa
            if na and nb.get("residence_id") == na.get("residence_id"):
                nb["residence_id"] = nb.get("workplace_id") or "taberna_el_roble"

        for self_n, other_n in ((name_a, name_b), (name_b, name_a)):
            ag = world_server.active_agents.get(self_n)
            if ag and getattr(ag.memory, "cortex", None):
                cx = ag.memory.cortex
                cx.bi_temporal.assert_fact(
                    subject=self_n, predicate="estado_civil", object_value=f"divorciado de {other_n}",
                    tick=tick, source_type="direct_observation", source_agent=self_n, confidence=0.99,
                    tags=["divorcio", "familia", "estado_civil"],
                )
                ev = cx.record_event(
                    event_text=f"Ruptura matrimonial (T-{tick}): me separé y divorcié de {other_n}. Motivo: {reason}.",
                    tick=tick, importance=0.92, valence=-0.75,
                    entities=[self_n, other_n, "divorcio", "familia"], provenance="direct_experience",
                )
                ev.metadata["protected_landmark"] = True
                ag.sheet.emotions.apply_emotional_event(delta_pleasure=-0.45, delta_arousal=+0.30, delta_dominance=-0.10)

        if hasattr(world_server, "world_history"):
            world_server.world_history.record_event(
                event_type="divorce",
                tick=tick,
                calendar_year=world_server.chronos.calendar_year,
                location_id=world_server.npcs.get(name_a, {}).get("residence_id", "world"),
                region="global",
                action_summary=f"{name_a} y {name_b} disuelven su matrimonio ({reason}).",
                participants=[name_a, name_b],
                metadata={"reason": reason},
            )
        return {"success": True, "ex_spouses": [name_a, name_b], "reason": reason, "tick": tick}

    def conceive_child(self, mother_name: str, father_name: str, world_server: Any,
                       tick: int, allow_extramarital: bool = False) -> Dict[str, Any]:
        """Inicia una gestación verificada que culminará en el nacimiento de un nuevo NPC dinámico."""
        if len(world_server.npcs) >= self.config.max_population:
            return {"success": False, "reason": f"Tope poblacional alcanzado ({self.config.max_population} NPCs)."}
        if mother_name not in world_server.npcs or father_name not in world_server.npcs:
            return {"success": False, "reason": "Uno o ambos progenitores no existen."}
        if mother_name == father_name or self.are_closely_related(mother_name, father_name):
            return {"success": False, "reason": "Progenitores incompatibles por consanguinidad."}

        m_npc = world_server.npcs[mother_name]
        f_npc = world_server.npcs[father_name]
        if int(m_npc.get("age", 25)) < 18 or int(f_npc.get("age", 25)) < 18:
            return {"success": False, "reason": "Los progenitores deben ser adultos (>= 18 años)."}
        if int(m_npc.get("age", 25)) > 48:
            return {"success": False, "reason": f"{mother_name} supera la edad fértil (48 años)."}
        if any(p.status == "active" and p.mother == mother_name for p in self.pregnancies):
            return {"success": False, "reason": f"{mother_name} ya tiene una gestación en curso."}

        is_married_pair = (self.spouses.get(mother_name) == father_name)
        is_extra = not is_married_pair
        if is_extra and not allow_extramarital:
            return {"success": False, "reason": f"{mother_name} y {father_name} no están casados."}

        self._pregnancy_counter += 1
        preg = PregnancyRecord(
            pregnancy_id=f"preg_{tick}_{self._pregnancy_counter:03d}",
            mother=mother_name,
            father=father_name,
            conceived_tick=tick,
            due_tick=tick + self.config.gestation_ticks,
            is_extramarital=is_extra,
            status="active",
        )
        self.pregnancies.append(preg)
        if len(self.pregnancies) > 220:
            actives = [p for p in self.pregnancies if p.status == "active"]
            delivered = [p for p in self.pregnancies if p.status != "active"]
            if len(delivered) > 200:
                self.pregnancies = actives + delivered[-200:]
        return {"success": True, "pregnancy": asdict(preg)}

    def _pick_unique_baby_name(self, gender: str, existing_names: Set[str]) -> str:
        pool = BABY_NAMES_FEMALE if gender == "Femenino" else BABY_NAMES_MALE
        for cand in pool:
            if cand not in existing_names:
                return cand
        idx = 2
        while True:
            cand = f"{pool[idx % len(pool)]} {idx}"
            if cand not in existing_names:
                return cand
            idx += 1

    def deliver_due_births(self, world_server: Any, tick: int) -> List[Dict[str, Any]]:
        """Completa las gestaciones cuyo due_tick ha llegado, creando nuevos NPCs reales en el mundo."""
        births: List[Dict[str, Any]] = []
        for preg in self.pregnancies:
            if preg.status != "active" or tick < preg.due_tick:
                continue
            if len(world_server.npcs) >= self.config.max_population:
                preg.status = "delivered"
                continue

            m_npc = world_server.npcs.get(preg.mother)
            f_npc = world_server.npcs.get(preg.father)
            if not m_npc or not f_npc:
                preg.status = "delivered"
                continue

            gender = "Femenino" if (tick + self._pregnancy_counter) % 2 == 0 else "Masculino"
            child_name = self._pick_unique_baby_name(gender, set(world_server.npcs.keys()))
            family_name = m_npc.get("family") if str(m_npc.get("family", "")).startswith("Familia ") else f_npc.get("family", f"Familia {preg.mother}")
            home_id = m_npc.get("residence_id", "plaza_valle")
            parent_work_id = m_npc.get("workplace_id", home_id)

            # Herencia cultural y temperamental combinada de ambos progenitores
            m_vals = list(m_npc.get("values") or ["Familia", "Honestidad"])
            f_vals = list(f_npc.get("values") or ["Trabajo honrado", "Curiosidad"])
            child_values = list(dict.fromkeys([m_vals[0], f_vals[0], "Lazos familiares"]))
            m_pad = m_npc.get("pad") or {"pleasure": 0.3, "arousal": 0.3, "dominance": 0.3}
            f_pad = f_npc.get("pad") or {"pleasure": 0.3, "arousal": 0.3, "dominance": 0.3}
            child_pad = {
                "pleasure": round((m_pad.get("pleasure", 0.3) + f_pad.get("pleasure", 0.3)) / 2.0 + 0.10, 2),
                "arousal": round((m_pad.get("arousal", 0.3) + f_pad.get("arousal", 0.3)) / 2.0, 2),
                "dominance": round(max(0.15, (m_pad.get("dominance", 0.3) + f_pad.get("dominance", 0.3)) / 2.0 - 0.10), 2),
            }

            from core.era_engine import era_terms
            world_label = era_terms(world_server)["world_name"]
            new_npc = {
                "name": child_name,
                "family": family_name,
                "age": 0,
                "gender": gender,
                "role": f"Infante de {family_name}",
                "inherited_role_potential": f_npc.get("role") or m_npc.get("role") or "Artesano",
                "residence_id": home_id,
                "workplace_id": home_id,
                "parent_workplace_id": parent_work_id,
                "current_location": home_id,
                "hobby": m_npc.get("hobby") or f_npc.get("hobby") or "Escuchar cuentos de la familia",
                "pad": child_pad,
                "values": child_values,
                "dialogue_tone": "Curioso, inocente y cercano a su familia",
                "existential_longing": f"Crecer junto a {preg.mother} y {preg.father} y labrar su propio destino en {world_label}",
                "shift_type": "diurnal",
                "life_stage": "infante",
                "marital_status": "soltero",
                "spouse_name": None,
                "origin": "born_in_simulation",
                "born_tick": tick,
                "birth_parents": [preg.mother, preg.father],
            }

            # Registrar el nuevo NPC en el mundo vivo, ubicaciones, facción y grafo genealógico
            world_server.npcs[child_name] = new_npc
            self.dynamic_npcs[child_name] = new_npc
            loc = world_server.locations.get(home_id)
            if loc and child_name not in loc.occupants:
                loc.occupants.append(child_name)
            if hasattr(world_server, "governance"):
                w_loc = world_server.locations.get(parent_work_id)
                biome = w_loc.region if w_loc else "valle"
                fid = world_server.governance.get_faction(child_name, new_npc["inherited_role_potential"], biome)
                new_npc["faction_id"] = fid

            self._add_parent_child(preg.mother, child_name)
            self._add_parent_child(preg.father, child_name)
            preg.status = "delivered"
            preg.child_name = child_name

            # Crear vínculos afectivos iniciales fuertes con padres, hermanos y abuelos
            if hasattr(world_server, "social_bonds"):
                for p_name in (preg.mother, preg.father):
                    world_server.social_bonds.record_social_interaction(
                        p_name, child_name, delta_affinity=+0.80, delta_trust=+0.85,
                        delta_romantic=0.0, delta_respect=+0.20, tick=tick, kinship=self
                    )
                for sib in self.get_siblings(child_name):
                    world_server.social_bonds.record_social_interaction(
                        sib, child_name, delta_affinity=+0.50, delta_trust=+0.55,
                        delta_romantic=0.0, delta_respect=+0.10, tick=tick, kinship=self
                    )

            # Registrar hito protegido en los córtex de padres y abuelos hidratados
            relatives_to_notify = set([preg.mother, preg.father] + self.get_grandparents(child_name) + self.get_uncles_aunts(child_name))
            for rel_n in relatives_to_notify:
                ag = world_server.active_agents.get(rel_n)
                if ag and getattr(ag.memory, "cortex", None):
                    cx = ag.memory.cortex
                    rel_info = self.get_relationship(rel_n, child_name, world_server.npcs)
                    cx.add_entity_relation(rel_n, child_name, "PARENT_OF" if rel_info["code"] == "parent" else "FAMILY_OF", weight=0.95, sentiment=+0.85, tick=tick, notes=f"Nacimiento T-{tick}")
                    ev = cx.record_event(
                        event_text=f"Nacimiento en la familia (T-{tick}): nació {child_name} ({family_name}), hijo/a de {preg.mother} y {preg.father}. Soy su {rel_info['label_es']}.",
                        tick=tick, importance=0.95, valence=+0.85,
                        entities=[rel_n, child_name, preg.mother, preg.father, "nacimiento", "familia"],
                        provenance="direct_experience",
                    )
                    ev.metadata["protected_landmark"] = True
                    ag.sheet.emotions.apply_emotional_event(delta_pleasure=+0.40, delta_arousal=+0.20, delta_dominance=+0.10)

            self._emit_ritual(
                world_server, tick,
                ritual_type="birth",
                attractor_id=f"attr_nac_{preg.pregnancy_id}",
                title=f"Nacimiento de {child_name} ({family_name})",
                description=f"La comarca celebra la llegada al mundo de {child_name}, descendiente de {preg.mother} y {preg.father}.",
                location_id="plaza_valle",
                location_name="Plaza Mayor del Valle",
                tags=["familia", "nacimiento", "solidaridad", "amistad", child_name.lower()],
                valence=+0.50,
                duration_ticks=96,
            )

            if hasattr(world_server, "world_history"):
                world_server.world_history.record_event(
                    event_type="birth",
                    tick=tick,
                    calendar_year=world_server.chronos.calendar_year,
                    location_id=home_id,
                    region=world_server.locations[home_id].region if home_id in world_server.locations else "global",
                    action_summary=f"Nace {child_name} ({family_name}), descendiente de {preg.mother} y {preg.father}.",
                    participants=[preg.mother, preg.father, child_name],
                    metadata={"pregnancy_id": preg.pregnancy_id, "is_extramarital": preg.is_extramarital},
                )
            births.append({
                "child_name": child_name,
                "gender": gender,
                "family": family_name,
                "mother": preg.mother,
                "father": preg.father,
                "is_extramarital": preg.is_extramarital,
                "tick": tick,
            })
        return births

    # ------------------------------------------------------------------
    # 4. ENVEJECIMIENTO, ETAPAS VITALES Y MORTALIDAD OPCIONAL CON HERENCIA
    # ------------------------------------------------------------------
    def tick_demography(self, world_server: Any, tick: int) -> List[Dict[str, Any]]:
        """Procesa nacimientos cumplidos, crecimiento de niños dinámicos, envejecimiento anual y herencia opcional."""
        events: List[Dict[str, Any]] = []

        # 1. Partos cumplidos
        for b in self.deliver_due_births(world_server, tick):
            events.append({"type": "birth", **b})

        # 2. Crecimiento de etapas vitales de NPCs nacidos en simulación
        st_ticks = max(96, self.config.stage_ticks)
        for cname, cdict in list(self.dynamic_npcs.items()):
            if cname not in world_server.npcs:
                continue
            elapsed = max(0, tick - int(cdict.get("born_tick", 0)))
            if self.config.mode == "lab":
                # 1 estación (91d) por etapa: infante (0), niño (1), aprendiz (2), adulto (3+)
                stage_idx = elapsed // st_ticks
                target_age = min(18 + max(0, stage_idx - 3), [0, 7, 14, 18][min(3, stage_idx)])
            else:
                target_age = elapsed // (365 * 96)
            new_stage = self._stage_from_age(target_age)
            old_stage = cdict.get("life_stage", "infante")
            cdict["age"] = target_age
            if new_stage != old_stage:
                cdict["life_stage"] = new_stage
                if new_stage == "niño":
                    cdict["role"] = f"Niño/a curioso/a de {cdict['family']}"
                elif new_stage == "aprendiz":
                    cdict["role"] = f"Aprendiz de {cdict.get('inherited_role_potential', 'Oficio del Valle')}"
                    cdict["workplace_id"] = cdict.get("parent_workplace_id", cdict["residence_id"])
                elif new_stage == "adulto":
                    cdict["role"] = cdict.get("inherited_role_potential", "Artesano del Valle")
                    cdict["workplace_id"] = cdict.get("parent_workplace_id", cdict["residence_id"])
                events.append({
                    "type": "life_stage_transition",
                    "npc": cname,
                    "old_stage": old_stage,
                    "new_stage": new_stage,
                    "age": target_age,
                    "tick": tick,
                })

        # 3. Envejecimiento anual de toda la población + mortalidad natural opcional (>80 años)
        cur_year = world_server.chronos.year
        if cur_year > self._last_aged_year:
            years_delta = cur_year - self._last_aged_year
            self._last_aged_year = cur_year
            for name, npc in list(world_server.npcs.items()):
                if name in self.dynamic_npcs and self.config.mode == "lab":
                    continue
                npc["age"] = int(npc.get("age", 30)) + years_delta
                npc["life_stage"] = self._stage_from_age(npc["age"])
                if self.config.mortality_enabled and npc["age"] >= 80:
                    death_prob = min(0.65, 0.12 + (npc["age"] - 80) * 0.06)
                    if random.random() < death_prob:
                        d_ev = self._process_natural_passing(name, world_server, tick)
                        if d_ev:
                            events.append(d_ev)

        return events

    def _process_natural_passing(self, npc_name: str, world_server: Any, tick: int) -> Optional[Dict[str, Any]]:
        """Registra fallecimiento natural por vejez, continuidad en 7 capas, luto en familiares y herencia."""
        if npc_name not in world_server.npcs:
            return None
        # Ejecutar continuidad generacional en 7 capas (documentos, taller, reputación, conocimiento perdido, historia)
        # ANTES de retirar al NPC del censo activo (la plata la reparte este método para 100% compatibilidad v1).
        if hasattr(world_server, "continuity"):
            world_server.continuity.process_npc_death_legacy(
                world_server=world_server,
                deceased_name=npc_name,
                tick=tick,
                cause_of_death="vejez",
                transfer_silver=False,
            )
        npc = world_server.npcs.pop(npc_name, None)
        if not npc:
            return None
        for loc in world_server.locations.values():
            if npc_name in loc.occupants:
                loc.occupants.remove(npc_name)

        # Herencia de plata del agente si estaba hidratado
        estate_silver = 0.0
        ag_dead = world_server.active_agents.pop(npc_name, None)
        if ag_dead:
            estate_silver = round(float(ag_dead.sheet.inventory.silver_coins), 2)

        sp = self.spouses.pop(npc_name, None)
        if sp:
            self.spouses.pop(sp, None)
            if sp in world_server.npcs:
                world_server.npcs[sp]["marital_status"] = "viudo"
                world_server.npcs[sp]["spouse_name"] = None
            for m in reversed(self.marriages):
                if m.status == "active" and {m.spouse_a, m.spouse_b} == {npc_name, sp}:
                    m.status = "widowed"
                    m.ended_tick = tick
                    m.end_reason = f"Fallecimiento natural de {npc_name}"
                    break

        heirs = [h for h in ([sp] if sp else []) + self.get_children(npc_name) if h and h in world_server.npcs]
        share = round(estate_silver / len(heirs), 2) if (heirs and estate_silver > 0) else 0.0
        from core.era_engine import era_terms
        terms = era_terms(world_server)
        for h in heirs:
            hag = world_server.active_agents.get(h)
            if hag:
                if share > 0:
                    hag.sheet.inventory.silver_coins = round(hag.sheet.inventory.silver_coins + share, 2)
                cx = getattr(hag.memory, "cortex", None)
                if cx:
                    ev = cx.record_event(
                        event_text=f"Luto familiar (T-{tick}): falleció {npc_name} a los {npc['age']} años. Recibí herencia de {share:.2f} {terms['currency_symbol']}.",
                        tick=tick, importance=0.95, valence=-0.80,
                        entities=[h, npc_name, "luto", "herencia", "familia"], provenance="direct_experience",
                    )
                    ev.metadata["protected_landmark"] = True
                    hag.sheet.emotions.apply_emotional_event(delta_pleasure=-0.50, delta_arousal=-0.10, delta_dominance=-0.15)

        self.deceased_npcs[npc_name] = {
            "name": npc_name,
            "age_at_death": npc["age"],
            "family": npc.get("family"),
            "role": npc.get("role"),
            "death_tick": tick,
            "estate_silver": estate_silver,
            "heirs": heirs,
        }
        self._emit_ritual(
            world_server, tick,
            ritual_type="funeral",
            attractor_id=f"attr_duelo_{npc_name.lower().replace(' ', '_')}_{tick}",
            title=f"Velatorio y Homenaje a {npc_name}",
            description=f"Familiares y comunidad despiden a {npc_name} ({npc.get('role')}) tras una larga vida en {terms['world_name']}.",
            location_id="plaza_valle",
            location_name="Plaza Mayor del Valle",
            tags=["familia", "luto", "solidaridad", "gremio"],
            valence=-0.35,
            duration_ticks=96,
        )
        return {"type": "natural_passing", "npc": npc_name, "age": npc["age"], "estate_silver": estate_silver, "heirs": heirs, "tick": tick}

    def _emit_ritual(self, world_server: Any, tick: int, ritual_type: str, attractor_id: str,
                     title: str, description: str, location_id: str, location_name: str,
                     tags: List[str], valence: float, duration_ticks: int = 96):
        self.rituals_log.append({
            "tick": tick,
            "ritual_type": ritual_type,
            "title": title,
            "description": description,
            "location_id": location_id,
        })
        if len(self.rituals_log) > 60:
            self.rituals_log = self.rituals_log[-60:]
        if hasattr(world_server, "simulation") and hasattr(world_server.simulation, "narrative_fields"):
            world_server.simulation.narrative_fields.spawn_dynamic_attractor(
                attractor_id=attractor_id,
                title=title,
                description=description,
                location_id=location_id,
                location_name=location_name,
                thematic_tags=tags,
                valence_impact=valence,
                intensity=0.84,
                expires_at_tick=tick + duration_ticks,
            )

    def get_snapshot(self) -> Dict[str, Any]:
        return {
            "config": asdict(self.config),
            "active_marriages_count": len(self.spouses) // 2,
            "total_marriages_history": len(self.marriages),
            "parent_child_edges": sum(len(v) for v in self.children_of.values()),
            "active_pregnancies": [asdict(p) for p in self.pregnancies if p.status == "active"],
            "dynamic_births_count": len(self.dynamic_npcs),
            "dynamic_births": [
                {"name": n["name"], "age": n["age"], "life_stage": n["life_stage"], "family": n["family"], "parents": n.get("birth_parents", [])}
                for n in list(self.dynamic_npcs.values())[-12:]
            ],
            "deceased_count": len(self.deceased_npcs),
            "recent_marriages": [asdict(m) for m in self.marriages[-10:]],
            "recent_rituals": self.rituals_log[-10:],
        }

    def to_dict(self) -> Dict[str, Any]:
        return {
            "config": asdict(self.config),
            "parents_of": self.parents_of,
            "children_of": self.children_of,
            "adoptive_parents_of": self.adoptive_parents_of,
            "adopted_children_of": self.adopted_children_of,
            "guardians_of": self.guardians_of,
            "spouses": self.spouses,
            "ex_spouses": self.ex_spouses,
            "marriages": [asdict(m) for m in self.marriages],
            "pregnancies": [asdict(p) for p in self.pregnancies],
            "dynamic_npcs": self.dynamic_npcs,
            "deceased_npcs": self.deceased_npcs,
            "rituals_log": self.rituals_log[-40:],
            "_marriage_counter": self._marriage_counter,
            "_pregnancy_counter": self._pregnancy_counter,
            "_last_aged_year": self._last_aged_year,
        }

    def load_dict(self, data: Dict[str, Any], world_server: Optional[Any] = None):
        if not isinstance(data, dict):
            return
        cfg = data.get("config") or {}
        self.config = DemographyConfig(
            mode=cfg.get("mode", "lab"),
            mortality_enabled=bool(cfg.get("mortality_enabled", False)),
            max_population=int(cfg.get("max_population", 260)),
        )
        self.parents_of = {k: list(v) for k, v in data.get("parents_of", {}).items()}
        self.children_of = {k: list(v) for k, v in data.get("children_of", {}).items()}
        self.adoptive_parents_of = {k: list(v) for k, v in data.get("adoptive_parents_of", {}).items()}
        self.adopted_children_of = {k: list(v) for k, v in data.get("adopted_children_of", {}).items()}
        self.guardians_of = {k: list(v) for k, v in data.get("guardians_of", {}).items()}
        self.spouses = dict(data.get("spouses", {}))
        self.ex_spouses = {k: list(v) for k, v in data.get("ex_spouses", {}).items()}
        self.marriages = [MarriageRecord(**m) for m in data.get("marriages", [])]
        self.pregnancies = [PregnancyRecord(**p) for p in data.get("pregnancies", [])]
        self.dynamic_npcs = dict(data.get("dynamic_npcs", {}))
        self.deceased_npcs = dict(data.get("deceased_npcs", {}))
        self.rituals_log = list(data.get("rituals_log", []))
        self._marriage_counter = int(data.get("_marriage_counter", len(self.marriages)))
        self._pregnancy_counter = int(data.get("_pregnancy_counter", len(self.pregnancies)))
        self._last_aged_year = int(data.get("_last_aged_year", 1))
        self._initialized_catalog = True

        # Restaurar NPCs dinámicos nacidos (solo vivos) y retirar fallecidos en world_server
        if world_server is not None:
            for d_name in self.deceased_npcs:
                world_server.npcs.pop(d_name, None)
                world_server.active_agents.pop(d_name, None)
                for loc in world_server.locations.values():
                    if d_name in loc.occupants:
                        loc.occupants.remove(d_name)
            for cname, cdict in self.dynamic_npcs.items():
                if cname in self.deceased_npcs or not cdict.get("alive", True):
                    continue
                world_server.npcs[cname] = cdict
                loc_id = cdict.get("current_location") or cdict.get("residence_id")
                loc = world_server.locations.get(loc_id)
                if loc and cname not in loc.occupants:
                    loc.occupants.append(cname)
                if hasattr(world_server, "governance"):
                    world_server.governance.get_faction(cname, cdict.get("inherited_role_potential", cdict.get("role", "")))
            for name, npc in world_server.npcs.items():
                npc["marital_status"] = "casado" if name in self.spouses else ("divorciado" if self.ex_spouses.get(name) else "soltero")
                npc["spouse_name"] = self.spouses.get(name)
