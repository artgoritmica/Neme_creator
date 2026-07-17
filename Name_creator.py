import random

# Palabras con "sabor" seductor
adjetivos = [
    "sutil", "audaz", "cálido", "envolvente", "místico", "etéreo",
    "magnético", "líquido", "vivo", "turbio", "íntimo", "sereno",
    "ardiente", "brumoso", "cristalino", "dulce", "fugaz", "húmedo",
    "luminoso", "nítido", "pálido", "rudo", "suave", "tenue", "urgente"
]

sustantivos = [
    "susurro", "caricia", "sombra", "brisa", "rosa", "terciopelo",
    "nardo", "cobre", "seda", "fuego", "cielo", "luna", "beso",
    "abrazo", "latido", "eco", "niebla", "perla", "rubí", "espejo",
    "vientre", "garganta", "pétalo", "rastro", "destello"
]

# Plantillas (puedes añadir más)
plantillas = [
    "{adj} {sust}",
    "{sust} de {sust}",
    "{adj} {sust}",
    "La {sust} {adj}",   # ej. "La caricia ardiente"
    "{sust} {adj}"       # ej. "Rosa etérea"
]

def generar_nombre():
    adj = random.choice(adjetivos)
    sust1 = random.choice(sustantivos)
    sust2 = random.choice(sustantivos)
    plantilla = random.choice(plantillas)
    # Rellenamos la plantilla
    return plantilla.format(adj=adj.capitalize(), sust=sust1.capitalize(), sust2=sust2.capitalize())

# Pedimos al usuario cuántos nombres quiere
try:
    cantidad = int(input("¿Cuántos nombres de tipografía quieres generar? "))
except ValueError:
    cantidad = 5

print("\n--- Nombres sugeridos ---")
for i in range(cantidad):
    print(f"{i+1}. {generar_nombre()}")