# FCFS with 2 Processors + Índice de Servicio + SUMAS y PROMEDIOS

processes = [
    {"name": "A", "arrival": 0, "burst": 5},
    {"name": "B", "arrival": 2, "burst": 3},
    {"name": "C", "arrival": 3, "burst": 2},
    {"name": "D", "arrival": 4, "burst": 4},
    {"name": "E", "arrival": 5, "burst": 3}
]

# Inicialización de tiempos de CPU disponibles
cpu1_free = 0
cpu2_free = 0

results = []

for p in processes:  # FCFS → ya vienen ordenados por llegada
    start_time = min(cpu1_free, cpu2_free)
    if start_time < p["arrival"]:
        start_time = p["arrival"]

    finish_time = start_time + p["burst"]

    if cpu1_free <= cpu2_free:
        cpu1_free = finish_time
    else:
        cpu2_free = finish_time

    turnaround = finish_time - p["arrival"]
    wait = turnaround - p["burst"]
    index_service = round(p["burst"] / turnaround, 2)

    results.append({
        "Proceso": p["name"],
        "Llegada": p["arrival"],
        "B (Duración)": p["burst"],
        "C (Termina)": finish_time,
        "D (Duración Real)": turnaround,
        "E (Espera)": wait,
        "F (Índice Servicio)": index_service
    })

# Mostrar resultados
print("\nFCFS con 2 Procesadores — Resultados Finales:\n")
for r in results:
    print(r)

# SUMAS y PROMEDIOS
total_D = sum(r["D (Duración Real)"] for r in results)
total_E = sum(r["E (Espera)"] for r in results)
total_F = sum(r["F (Índice Servicio)"] for r in results)

print("\nSUMAS:")
print(f"Duración Real = {total_D}")
print(f"Espera = {total_E}")
print(f"Índice Servicio = {total_F}")

print("\nPROMEDIOS:")
print(f"Duración Real Promedio = {round(total_D / len(results), 2)}")
print(f"Espera Promedio = {round(total_E / len(results), 2)}")
print(f"Índice Servicio Promedio = {round(total_F / len(results), 2)}")
