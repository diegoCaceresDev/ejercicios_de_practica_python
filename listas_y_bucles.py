# --- INTRODUCCIÓN A LISTAS Y BUCLES ---

# 1. LISTAS (Arrays)
# En lugar de temp1, temp2, temp3... usamos corchetes []
temperaturas_semana = [22.5, 24.0, 19.5, 23.0, 25.5, 21.0, 20.0]

print("Lista completa de datos:", temperaturas_semana)
print(f"Total de muestras tomadas: {len(temperaturas_semana)}") # len() cuenta los datos

# 2. BUCLES (FOR LOOPS)
# Queremos analizar CADA dato uno por uno.
# Traducción: "Para cada 'temp' que esté dentro de 'temperaturas_semana'..."

suma_total = 0 # Acumulador vacío

print("\n--- Iniciando análisis diario ---")

for temp in temperaturas_semana:
    # Todo lo que esté indentado aquí se repite 7 veces
    print(f"Analizando lectura: {temp} °C")
    
    # Acumulamos para el promedio
    suma_total = suma_total + temp

    # Podemos meter un IF dentro del Bucle
    if temp > 24.0:
        print("  -> ¡Ojo! Día caluroso.")

# 3. CÁLCULO FINAL (Fuera del bucle)
promedio = suma_total / len(temperaturas_semana)

print("\n--- Resultados Semanales ---")
print(f"Temperatura promedio: {promedio:.2f} °C") # :.2f es para mostrar solo 2 decimales
