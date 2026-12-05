# logica.py: los cálculos y los textos de tu app.
# La app muestra lo que guardes en las variables de este archivo.
# No necesitas cambiar app.py.
# Solo ciclos, condicionales, listas y funciones.

from datos import cargar


# ==============================================================
# TU BASE DE DATOS
# ==============================================================
ARCHIVO = "accidentes_juarez.csv"

filas = cargar(ARCHIVO)


# ==============================================================
# TU APP
# ==============================================================
nombre_app = "Panel de Seguridad Vial"
descripcion_app = "Analiza accidentes y mejora la seguridad vial."

persona = "Jaime"
quien_es = "Una persona del área de seguridad vial del municipio de Ciudad Juarez."
decision = "En qué horarios y condiciones conviene reforzar las campañas y otras acciones de prevención."


# ==============================================================
# PREGUNTA 1
# ==============================================================
pregunta_1 = "¿En qué horario se concentran más accidentes?"


def _entero_seguro(valor, por_defecto=0):
    try:
        return int(float(valor))
    except (TypeError, ValueError):
        return por_defecto


def _clasificar_franja_horaria(hora):
    if 0 <= hora <= 5:
        return "Madrugada"
    if 6 <= hora <= 11:
        return "Mañana"
    if 12 <= hora <= 17:
        return "Tarde"
    return "Noche"


def _contar_por_franja_horaria():
    conteos = {
        "Madrugada": 0,
        "Mañana": 0,
        "Tarde": 0,
        "Noche": 0,
    }
    for fila in filas:
        hora = _entero_seguro(fila.get("hora"), -1)
        if 0 <= hora <= 23:
            franja = _clasificar_franja_horaria(hora)
            conteos[franja] += 1
    return conteos


def calcular_respuesta_1():
    conteos = _contar_por_franja_horaria()
    total = sum(conteos.values())
    if total == 0:
        return "No hay datos de hora suficientes para calcular la concentración por horario."

    franja_top = max(conteos, key=conteos.get)
    valor_top = conteos[franja_top]
    porcentaje = (valor_top / total) * 100

    return (
        f"Los accidentes se concentran principalmente en la {franja_top} "
        f"({valor_top:,} incidentes, {porcentaje:.1f}% del total). "
        f"Detalle: Madrugada (00-05h): {conteos['Madrugada']:,}, "
        f"Mañana (06-11h): {conteos['Mañana']:,}, "
        f"Tarde (12-17h): {conteos['Tarde']:,} y "
        f"Noche (18-23h): {conteos['Noche']:,}."
    )


respuesta_1 = calcular_respuesta_1()

titulo_grafica_1 = "Distribución de accidentes por franja horaria (00:00 a 23:00 hrs)"
opciones_grafica_1 = ["Madrugada", "Mañana", "Tarde", "Noche"]


def calcular_valores_grafica_1(opciones):
    conteos = _contar_por_franja_horaria()
    valores = []
    for opcion in opciones:
        valores.append(conteos.get(opcion, 0))
    return valores


valores_grafica_1 = calcular_valores_grafica_1(opciones_grafica_1)

pasos_1 = [
    "Se revisó la columna hora de cada accidente registrado en la base de datos.",
    "Se agruparon los registros en franjas horarias del día: Madrugada (00-05h), Mañana (06-11h), Tarde (12-17h) y Noche (18-23h).",
    "Se compararon los totales por franja para identificar el horario con mayor concentración de accidentes.",
]


# ==============================================================
# PREGUNTA 2
# ==============================================================
pregunta_2 = "¿Qué condición climática eleva más los accidentes?"


def _flotante_seguro(valor, por_defecto=0.0):
    try:
        return float(valor)
    except (TypeError, ValueError):
        return por_defecto


def _es_si(valor):
    return str(valor).strip().lower() in ("sí", "si", "s", "1", "true")


def _contar_por_condicion_climatica():
    conteos = {
        "Polvo": 0,
        "Lluvia": 0,
        "Niebla": 0,
        "Tormenta": 0,
    }
    for fila in filas:
        if _es_si(fila.get("polvo", "")):
            conteos["Polvo"] += 1
        if _flotante_seguro(fila.get("lluvia_mm"), 0.0) > 0.0:
            conteos["Lluvia"] += 1
        if _es_si(fila.get("niebla", "")):
            conteos["Niebla"] += 1
        if _es_si(fila.get("tormenta_electrica", "")):
            conteos["Tormenta"] += 1
    return conteos


def calcular_respuesta_2():
    conteos = _contar_por_condicion_climatica()
    total_condiciones = sum(conteos.values())

    if total_condiciones == 0:
        return "No se registraron accidentes bajo las condiciones climáticas evaluadas (Polvo, Lluvia, Niebla o Tormenta)."

    top_condicion = max(conteos, key=conteos.get)
    top_valor = conteos[top_condicion]
    porcentaje = (top_valor / total_condiciones) * 100

    return (
        f"{top_condicion} es la condición climática con más accidentes registrados "
        f"({top_valor:,} incidentes; {porcentaje:.1f}% entre las condiciones adversas evaluadas). "
        f"Totales: Polvo ({conteos['Polvo']:,}), Lluvia ({conteos['Lluvia']:,}), "
        f"Niebla ({conteos['Niebla']:,}) y Tormenta ({conteos['Tormenta']:,})."
    )


respuesta_2 = calcular_respuesta_2()

titulo_grafica_2 = "Total de accidentes registrados por condición climática (Polvo, Lluvia, Niebla y Tormenta)"
opciones_grafica_2 = ["Polvo", "Lluvia", "Niebla", "Tormenta"]


def calcular_valores_grafica_2(opciones):
    conteos = _contar_por_condicion_climatica()
    valores = []
    for opcion in opciones:
        valores.append(conteos.get(opcion, 0))
    return valores


valores_grafica_2 = calcular_valores_grafica_2(opciones_grafica_2)

pasos_2 = [
    "Se revisaron las columnas de condiciones climáticas (polvo, lluvia_mm, niebla y tormenta_electrica) en cada fila.",
    "Se contó cuántos accidentes ocurrieron en Polvo, Lluvia (lluvia_mm mayor a 0), Niebla y Tormenta.",
    "Se compararon los totales para identificar la condición climática con mayor número de accidentes.",
]


# ==============================================================
# PREGUNTA 3
# ==============================================================
pregunta_3 = "¿Aumentan los accidentes en quincena o fin de semana?"


def _promedios_diarios_periodo():
    accidentes_por_categoria = {
        "Quincena": 0,
        "Fin de semana": 0,
        "Día normal": 0,
    }
    fechas_por_categoria = {
        "Quincena": set(),
        "Fin de semana": set(),
        "Día normal": set(),
    }

    for fila in filas:
        es_quincena = _es_si(fila.get("quincena", ""))
        es_finde = _es_si(fila.get("fin_de_semana", ""))
        fecha = str(fila.get("fecha", "")).strip()

        if es_quincena:
            categoria = "Quincena"
        elif es_finde:
            categoria = "Fin de semana"
        else:
            categoria = "Día normal"

        accidentes_por_categoria[categoria] += 1
        if fecha:
            fechas_por_categoria[categoria].add(fecha)

    promedios = {}
    for categoria in ("Quincena", "Fin de semana", "Día normal"):
        num_dias = len(fechas_por_categoria[categoria])
        total_acc = accidentes_por_categoria[categoria]
        promedios[categoria] = round(total_acc / num_dias, 2) if num_dias > 0 else 0.0

    return promedios, accidentes_por_categoria


def calcular_respuesta_3():
    promedios, totales = _promedios_diarios_periodo()
    mayor_cat = max(promedios, key=promedios.get)
    return (
        f"El mayor promedio diario de accidentes se presenta en {mayor_cat} "
        f"({promedios[mayor_cat]:.2f} accidentes/día). "
        f"Promedios diarios: Quincena = {promedios['Quincena']:.2f} ({totales['Quincena']:,} total), "
        f"Fin de semana = {promedios['Fin de semana']:.2f} ({totales['Fin de semana']:,} total) y "
        f"Día normal = {promedios['Día normal']:.2f} ({totales['Día normal']:,} total)."
    )


respuesta_3 = calcular_respuesta_3()

titulo_grafica_3 = "Promedio diario de accidentes: Quincena vs. Fin de semana vs. Día normal"
opciones_grafica_3 = ["Quincena", "Fin de semana", "Día normal"]


def calcular_valores_grafica_3(opciones):
    promedios, _ = _promedios_diarios_periodo()
    valores = []
    for opcion in opciones:
        valores.append(promedios.get(opcion, 0.0))
    return valores


valores_grafica_3 = calcular_valores_grafica_3(opciones_grafica_3)

pasos_3 = [
    "Se clasificó cada registro según las columnas quincena y fin_de_semana (asignando los restantes a Día normal).",
    "Se contabilizó el total de accidentes y el número de días únicos de cada categoría.",
    "Se dividió el total de accidentes entre los días únicos para obtener el promedio diario y comparar los periodos.",
]