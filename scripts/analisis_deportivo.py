
# Script de análisis de resultados deportivos
# Autor: Paco (Desarrollador Técnico)
# Descripción: Analiza resultados de un campeonato y genera estadísticas

import pandas as pd
import matplotlib.pyplot as plt
import os

# Cargar el dataset desde la carpeta /datos
df = pd.read_csv('datos/resultados_campeonato.csv')

# Obtener todos los equipos participantes
equipos = list(set(df['equipo_local'].tolist() + df['equipo_visitante'].tolist()))

# Inicializar tabla de posiciones
tabla = {equipo: {'PJ': 0, 'PG': 0, 'PE': 0, 'PP': 0, 'GF': 0, 'GC': 0, 'Pts': 0} for equipo in equipos}

# Procesar cada partido
for _, row in df.iterrows():
    local = row['equipo_local']
    visitante = row['equipo_visitante']
    gl = row['goles_local']
    gv = row['goles_visitante']

    # Actualizar partidos jugados y goles
    tabla[local]['PJ'] += 1
    tabla[visitante]['PJ'] += 1
    tabla[local]['GF'] += gl
    tabla[local]['GC'] += gv
    tabla[visitante]['GF'] += gv
    tabla[visitante]['GC'] += gl

    # Asignar puntos según resultado
    if gl > gv:
        tabla[local]['PG'] += 1
        tabla[local]['Pts'] += 3
        tabla[visitante]['PP'] += 1
    elif gl == gv:
        tabla[local]['PE'] += 1
        tabla[visitante]['PE'] += 1
        tabla[local]['Pts'] += 1
        tabla[visitante]['Pts'] += 1
    else:
        tabla[visitante]['PG'] += 1
        tabla[visitante]['Pts'] += 3
        tabla[local]['PP'] += 1

# Convertir a DataFrame y ordenar por puntos
df_tabla = pd.DataFrame(tabla).T.sort_values('Pts', ascending=False)
df_tabla.index.name = 'Equipo'

# Guardar tabla en /resultados
df_tabla.to_csv('resultados/tabla_posiciones.csv')
print("Tabla de posiciones:")
print(df_tabla)

# Generar gráfico comparativo
plt.figure(figsize=(10, 6))
plt.bar(df_tabla.index, df_tabla['Pts'], color=['gold','silver','#cd7f32','steelblue','royalblue','navy'])
plt.title('Tabla de Posiciones - Campeonato')
plt.xlabel('Equipo')
plt.ylabel('Puntos')
plt.xticks(rotation=15)
plt.tight_layout()
plt.savefig('resultados/grafico_posiciones.png')
plt.show()
print("Grafico guardado en /resultados")
