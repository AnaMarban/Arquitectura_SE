# =========================================
# 1. ADQUISICION DEL CONOCIMIENTO
# =========================================

# Experto
# (simulado: el conocimiento viene de un doctor)
# "Si hay fiebre y tos → gripe"

# Ingeniero del conocimiento
# (traduce el conocimiento a reglas)

# Sensores / Datos
# (simulado con input del usuario)

# Base de datos
# (aquí simplemente lo representamos con variables)


# =========================================
# 2. REPRESENTACION DEL CONOCIMIENTO
# =========================================

# Módulo de adquisición del conocimiento


# Base de conocimiento (reglas)
base_conocimiento = [
    {
        "condiciones": ["fiebre", "tos"],
        "resultado": "gripe"
    },
    {
        "condiciones": ["dolor_cabeza"],
        "resultado": "migraña"
    }
]

# Base de hechos (datos actuales del usuario)
base_hechos = []


# =========================================
# 3. TRATAMIENTO DEL CONOCIMIENTO
# =========================================

# Interfaz de usuario
print("=== Sistema Experto Medico ===")
print("Ingresa tus sintomas (escribe 'fin' para terminar):")

while True:
    sintoma = input("Sintoma: ").lower()
    if sintoma == "fin":
        break
    base_hechos.append(sintoma)

# Motor de inferencia
def inferir(hechos, conocimiento):
    for regla in conocimiento:
        if all(condicion in hechos for condicion in regla["condiciones"]):
            return regla
    return None

regla_aplicada = inferir(base_hechos, base_conocimiento)

# Módulo de explicación
def explicar(regla):
    if regla:
        print("\nExplicacion:")
        print(f"Se detectó '{regla['resultado']}' porque se encontraron los sintomas: {', '.join(regla['condiciones'])}")
    else:
        print("\nNo se pudo determinar un diagnostico con los datos proporcionados.")


# =========================================
# 4. UTILIZACION DEL CONOCIMIENTO
# =========================================

# Usuario (recibe resultado)
print("\n=== Resultado ===")

if regla_aplicada:
    print(f"Diagnostico probable: {regla_aplicada['resultado']}")
else:
    print("No hay diagnostico claro.")

# Mostrar explicación
explicar(regla_aplicada)