import pandas as pd

# 1. CREACIÓN DE DATOS (Simulación de carga de archivos CSV)
# En un caso real, usaríamos pd.read_csv('libros.csv')
datos_libros = {
    'libro_id': [1, 2, 3, 4, 5],
    'titulo': ['El Quijote', 'Piranesi', 'El Cuento de la Criada', 'El Nombre del Viento', 'El Fin de la Muerte'],
    'genero': ['Clásico', 'Realismo Mágico', 'Distopía', 'Fantasía', 'Ciencia Ficción']
}

datos_puntuaciones = {
    'usuario_id': [101, 101, 102, 103, 104, 105, 106],
    'libro_id': [2, 3, 1, 2, 4, 3, 1],
    'puntuacion': [5, 4, 4, 5, 5, 2, 5]
}

# Convertimos los diccionarios en DataFrames de Pandas
df_libros = pd.DataFrame(datos_libros)
df_puntos = pd.DataFrame(datos_puntuaciones)

# 2. PROCESAMIENTO DE DATOS
# Combinamos (Merge) ambas tablas usando la columna común 'libro_id'
df_total = pd.merge(df_puntos, df_libros, on='libro_id')

# Agrupamos por título para calcular la nota media y el número de votos
recomendaciones = df_total.groupby('titulo').agg(
    nota_media=('puntuacion', 'mean'),
    votos=('puntuacion', 'count')
).reset_index()

# 3. LÓGICA DE RECOMENDACIÓN
# Filtramos libros con nota mayor a 4 y los ordenamos de mejor a peor
mejores_libros = recomendaciones[recomendaciones['nota_media'] >= 4].sort_values(by='nota_media', ascending=False)

print("--- SISTEMA DE RECOMENDACIÓN DE LIBROS ---")
print(mejores_libros)