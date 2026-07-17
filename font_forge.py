import streamlit as st
import random

# =====================================================
# 1. EL GRAN DICCIONARIO (LEXICON)
# =====================================================
# Estructura: LEXICON[idioma][estilo] = {"adj": [...], "noun": [...]}
LEXICON = {
    "latín": {
        "romántico": {
            "adj": ["Dulcis", "Amabilis", "Ardens", "Candidus", "Fervens"],
            "noun": ["Amor", "Lux", "Caelum", "Cor", "Anima", "Aurora", "Stella"]
        },
        "oscuro": {
            "adj": ["Tenebris", "Niger", "Funestus", "Atrox", "Obscurus"],
            "noun": ["Umbra", "Nox", "Mors", "Infernum", "Vultur", "Fatum"]
        },
        "naturaleza": {
            "adj": ["Viridis", "Florens", "Vastus", "Celeris"],
            "noun": ["Terra", "Ignis", "Aqua", "Ventus", "Flos", "Lupus", "Arbor"]
        },
        "cósmico": {
            "adj": ["Aeternus", "Luminosus", "Vastus", "Rotundus"],
            "noun": ["Astra", "Nebula", "Orion", "Sirius", "Galaxia", "Vortex"]
        },
        "moderno": {
            "adj": ["Acerbus", "Nudus", "Rapidus", "Solidus"],
            "noun": ["Vox", "Flux", "Apex", "Core", "Pulse", "Nexus"]
        },
        "mitológico": {
            "adj": ["Divinus", "Herous", "Magnus"],
            "noun": ["Aether", "Gaia", "Eros", "Nyx", "Morpheus", "Selene", "Atlas", "Avalon"]
        }
    },
    "español": {
        "romántico": {
            "adj": ["Sutil", "Ardiente", "Cálido", "Íntimo", "Sereno", "Dulce"],
            "noun": ["Beso", "Caricia", "Susurro", "Luna", "Seda", "Terciopelo", "Rubí", "Perla"]
        },
        "oscuro": {
            "adj": ["Lóbrego", "Tenebroso", "Funesto", "Vasto"],
            "noun": ["Sombra", "Niebla", "Abismo", "Eclipse", "Cuervo", "Hielo"]
        },
        "naturaleza": {
            "adj": ["Verdoso", "Florido", "Árido", "Salvaje"],
            "noun": ["Río", "Sierra", "Lago", "Viento", "Fuego", "Tierra", "Roble", "Jazmín"]
        },
        "cósmico": {
            "adj": ["Estelar", "Nebuloso", "Infinito"],
            "noun": ["Cielo", "Cometa", "Galaxia", "Púlsar", "Vórtice"]
        },
        "moderno": {
            "adj": ["Ágil", "Crudo", "Líquido", "Plano"],
            "noun": ["Pixel", "Void", "Glitch", "Shift", "Sync", "Croma"]
        },
        "mitológico": {
            "adj": ["Épico", "Mítico", "Sacro"],
            "noun": ["Olimpo", "Atlántida", "Elíseo", "Avalón", "Némesis", "Iris"]
        }
    },
    "francés": {
        "romántico": {
            "adj": ["Doux", "Chaud", "Éthéré", "Tendre", "Furtif"],
            "noun": ["Amour", "Soupir", "Velours", "Étoile", "Rose", "Brise", "Éclat"]
        },
        "oscuro": {
            "adj": ["Sombre", "Mystérieux", "Brumeux", "Féroce"],
            "noun": ["Ombre", "Brume", "Noirceur", "Cauchemar", "Ravage"]
        },
        "naturaleza": {
            "adj": ["Floral", "Sauvage", "Céleste"],
            "noun": ["Forêt", "Rivière", "Montagne", "Orage", "Feu", "Lierre"]
        },
        "cósmico": {
            "adj": ["Cosmique", "Lumineux", "Profond"],
            "noun": ["Nébuleuse", "Comète", "Galaxie", "Éther", "Orion"]
        },
        "moderno": {
            "adj": ["Minimal", "Radical", "Fluide"],
            "noun": ["Apex", "Flux", "Veil", "Cortex", "Zen", "Nova"]
        },
        "mitológico": {
            "adj": ["Divin", "Héroïque"],
            "noun": ["Avalon", "Camelot", "Morphée", "Élysée", "Gaïa"]
        }
    },
    "inglés": {
        "romántico": {
            "adj": ["Silken", "Tender", "Lush", "Velvet", "Warm"],
            "noun": ["Whisper", "Blush", "Ember", "Silk", "Glow", "Vow", "Grace"]
        },
        "oscuro": {
            "adj": ["Shadowy", "Bleak", "Grim", "Haunting"],
            "noun": ["Shadow", "Mist", "Raven", "Gloom", "Wraith", "Ash"]
        },
        "naturaleza": {
            "adj": ["Wild", "Earthy", "Crisp", "Mossy"],
            "noun": ["Pine", "Ridge", "Creek", "Flame", "Storm", "Root", "Fern"]
        },
        "cósmico": {
            "adj": ["Stellar", "Nebulous", "Vast", "Celestial"],
            "noun": ["Star", "Nova", "Comet", "Orbit", "Eclipse", "Aurora"]
        },
        "moderno": {
            "adj": ["Sleek", "Edgy", "Bold", "Harsh"],
            "noun": ["Core", "Edge", "Shift", "Pulse", "Apex", "Zen", "Void"]
        },
        "mitológico": {
            "adj": ["Epic", "Mythic", "Divine"],
            "noun": ["Aether", "Nyx", "Odin", "Freya", "Gaia", "Atlas", "Avalon"]
        }
    }
}

# Prefijos y sufijos para el modo SINTÉTICO
PREFIXES = ["Astra", "Nebula", "Velo", "Lux", "Nyx", "Aure", "Cael", "Ignis",
            "Umbr", "Sel", "Mor", "Aet", "Vort", "Puls", "Crom", "Zen", "Vor",
            "Ferv", "Cand", "Terre", "Aqui", "Vent", "Flux", "Apex", "Cortex"]

SUFFIXES = ["is", "on", "um", "ax", "or", "ix", "us", "ar", "ium", "an", "os", "as",
            "el", "is", "os", "a", "yn", "ar", "on", "ium"]

# =====================================================
# 2. LÓGICA DE GENERACIÓN
# =====================================================
def flatten_words(selected_langs, selected_themes):
    """Extrae adjetivos y sustantivos según filtros."""
    adj_pool, noun_pool = [], []
    for lang, themes in LEXICON.items():
        if lang not in selected_langs:
            continue
        for theme, words in themes.items():
            if theme not in selected_themes:
                continue
            adj_pool.extend(words.get("adj", []))
            noun_pool.extend(words.get("noun", []))
    # Si no hay nada, usar todo el diccionario (fallback)
    if not adj_pool or not noun_pool:
        for lang, themes in LEXICON.items():
            for theme, words in themes.items():
                adj_pool.extend(words.get("adj", []))
                noun_pool.extend(words.get("noun", []))
    return list(set(adj_pool)), list(set(noun_pool))  # eliminar duplicados

def generate_classic(adj_pool, noun_pool):
    """Modo Clásico: Adjetivo + Sustantivo (con y sin 'de')."""
    adj = random.choice(adj_pool)
    noun1 = random.choice(noun_pool)
    noun2 = random.choice(noun_pool)
    templates = [
        f"{adj} {noun1}",
        f"{noun1} de {noun2}",
        f"{noun1} {adj}",
        f"La {noun1} {adj}"  # toque poético
    ]
    return random.choice(templates)

def generate_synthetic():
    """Modo Sintético: mezcla prefijo + sufijo + raíz ocasional."""
    # A veces combinamos dos prefijos o un prefijo + sufijo
    if random.random() < 0.6:
        p1 = random.choice(PREFIXES)
        s1 = random.choice(SUFFIXES)
        # Recortamos para evitar sílabas repetidas muy largas
        if p1.endswith(('a', 'e', 'i', 'o', 'u')) and s1.startswith(('a', 'e', 'i', 'o', 'u')):
            p1 = p1[:-1]
        return p1 + s1
    else:
        # Combinación de dos prefijos (más raro, suena muy épico)
        p1 = random.choice(PREFIXES)
        p2 = random.choice(PREFIXES)
        # Unir con elegancia
        if p1.endswith(('a', 'e', 'i', 'o', 'u')) and p2.startswith(('a', 'e', 'i', 'o', 'u')):
            return p1 + p2.lower()
        return p1 + p2

def generate_names(count, selected_langs, selected_themes, mode):
    adj_pool, noun_pool = flatten_words(selected_langs, selected_themes)
    results = []
    for _ in range(count):
        if mode == "Clásico (palabras)":
            results.append(generate_classic(adj_pool, noun_pool))
        else:  # Sintético
            results.append(generate_synthetic())
    return results

# =====================================================
# 3. INTERFAZ WEB (STREAMLIT)
# =====================================================
st.set_page_config(page_title="Font Forge 🖋️", layout="centered")
st.title("🖋️ Font Forge — Nombres de Tipografía Seductores")
st.markdown("*Millones de fuentes, infinitas combinaciones. Elige tu veneno.*")

with st.sidebar:
    st.header("⚙️ Filtros")
    all_langs = list(LEXICON.keys())
    all_themes = list(LEXICON["latín"].keys())  # asumimos que todos tienen los mismos temas

    selected_langs = st.multiselect(
        "Idiomas", all_langs, default=all_langs
    )
    selected_themes = st.multiselect(
        "Estilos / Conceptos", all_themes, default=all_themes
    )
    mode = st.radio(
        "Modo de generación",
        ["Clásico (palabras)", "Sintético (mezcla de raíces)"],
        index=0,
        help="Clásico: combina adjetivos y sustantivos. Sintético: crea palabras nuevas."
    )
    count = st.slider("Cantidad", 1, 20, 5)

    generate_btn = st.button("✨ Generar nuevos nombres", use_container_width=True)

# Inicializar estado de sesión para persistir nombres
if "names" not in st.session_state:
    st.session_state.names = []

if generate_btn:
    with st.spinner("Tejiendo nombres..."):
        st.session_state.names = generate_names(
            count, selected_langs, selected_themes, mode
        )

# Mostrar resultados
if st.session_state.names:
    st.divider()
    cols = st.columns(2)
    for i, name in enumerate(st.session_state.names):
        with cols[i % 2]:
            st.markdown(f"### {i+1}. {name}")
else:
    st.info("Ajusta los filtros y pulsa 'Generar nuevos nombres' para empezar.")

st.caption("💡 Tip: Prueba a mezclar solo 'Latín' + 'Oscuro' para un toque gótico, o 'Francés' + 'Romántico' para algo delicado.")