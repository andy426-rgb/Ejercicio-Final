# -*- coding: utf-8 -*-
"""
Script de Análisis - Examen Final: Costo de Vida 2017
Desarrollado para la entrega del repositorio de GitHub.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 1. Configuración inicial del estilo de los gráficos
sns.set_theme(style="whitegrid")
plt.rcParams.update({
    'font.size': 11, 
    'axes.labelsize': 12, 
    'axes.titlesize': 14, 
    'xtick.labelsize': 10, 
    'ytick.labelsize': 10
})

# 2. Cargar el dataset estructurado
# El script buscará el archivo dentro de la carpeta 'data'
try:
    df = pd.read_csv('data/cost_of_living_clean.csv')
except FileNotFoundError:
    print("Error: No se encontró el archivo 'cost_of_living_clean.csv' dentro de la carpeta 'data'.")
    print("Asegúrate de crear la carpeta 'data' y colocar el archivo CSV allí.")
    exit()

# Agregar una columna interna de Continente para el gráfico de América
# (Mapeo básico para asegurar que salgan los países de América correctamente)
paises_america = [
    "Bermuda", "Bahamas", "United States", "Canada", "Puerto Rico", "Uruguay", 
    "Chile", "Costa Rica", "Brazil", "Argentina", "Panama", "Peru", "Mexico", 
    "Colombia", "Bolivia", "Paraguay", "Venezuela"
]
df['Continent'] = df['Countries'].apply(lambda x: 'América' if x in paises_america else 'Otros')

# 3. Crear la carpeta para guardar los gráficos si no existe
os.makedirs("graficos", exist_ok=True)

print("Generando visualizaciones del Examen Final...")

# =========================================================================
# VISUALIZACIÓN 1: Los 10 países con el costo de vida más alto
# =========================================================================
plt.figure(figsize=(10, 5))
top_10_altos = df.head(10)
sns.barplot(x="Cost of Living", y="Countries", data=top_10_altos, palette="Reds_r")
plt.title("Top 10 Países con el Costo de Vida más Alto (2017)")
plt.xlabel("Índice de Costo de Vida")
plt.ylabel("País")
plt.tight_layout()
plt.savefig("graficos/top_10_mas_caros.png", dpi=300)
plt.close()
print("- Gráfico 1 guardado en 'graficos/top_10_mas_caros.png'")

# =========================================================================
# VISUALIZACIÓN 2: Los 10 países con el costo de vida más bajo
# =========================================================================
plt.figure(figsize=(10, 5))
# Tomamos los últimos 10 y los invertimos para que el más barato salga arriba
top_10_bajos = df.tail(10).iloc[::-1] 
sns.barplot(x="Cost of Living", y="Countries", data=top_10_bajos, palette="Greens")
plt.title("Top 10 Países con el Costo de Vida más Bajo (2017)")
plt.xlabel("Índice de Costo de Vida")
plt.ylabel("País")
plt.tight_layout()
plt.savefig("graficos/top_10_mas_baratos.png", dpi=300)
plt.close()
print("- Gráfico 2 guardado en 'graficos/top_10_mas_baratos.png'")

# =========================================================================
# VISUALIZACIÓN 3: El costo de vida de los países de América (Destacando a Perú)
# =========================================================================
plt.figure(figsize=(10, 6))
df_america = df[df["Continent"] == "América"].sort_values(by="Cost of Living", ascending=False)

# Pintamos todas las barras de azul, excepto Perú que irá en rojo para resaltarlo
colors = ['#1f77b4' if pais != 'Peru' else '#d62728' for pais in df_america['Countries']]

sns.barplot(x="Cost of Living", y="Countries", data=df_america, palette=colors)
plt.title("Costo de Vida en los Países de América (2017)")
plt.xlabel("Índice de Costo de Vida")
plt.ylabel("País")
plt.tight_layout()
plt.savefig("graficos/costo_vida_america.png", dpi=300)
plt.close()
print("- Gráfico 3 guardado en 'graficos/costo_vida_america.png'")

print("\n¡Proceso completado con éxito! Todos los gráficos han sido generados.")