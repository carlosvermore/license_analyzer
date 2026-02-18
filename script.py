import pandas as pd

input_file = input("Ingrese el nombre del archivo CSV (con extensión): ")
df = pd.read_csv(input_file)



df_agrupado = df.groupby(['APLICACION', 'PRODUCTO'])['Max Licencias'].sum().reset_index()


df_agrupado = df_agrupado.sort_values(['APLICACION', 'Max Licencias'], ascending=[True, False])

resultados = []

for app, grupo in df_agrupado.groupby('APLICACION'):
    # El de arriba es el máximo
    max_row = grupo.iloc[0]
    
    # Si hay más de un producto, el de abajo es el mínimo. Si no, es N/A.
    if len(grupo) > 1:
        min_row_prod = grupo.iloc[-1]['PRODUCTO']
        min_row_val = grupo.iloc[-1]['Max Licencias']
    else:
        min_row_prod = 'N/A'
        min_row_val = 0
    
    resultados.append({
        'APLICACION': app,
        'Producto_Max_Licencias': max_row['PRODUCTO'],
        'Valor_Max_Licencias': max_row['Max Licencias'],
        'Producto_Min_Licencias': min_row_prod,
        'Valor_Min_Licencias': min_row_val
    })

df_resumen = pd.DataFrame(resultados)

# --- EXPORTACIÓN ---
columnas_finales = [
    'APLICACION', 
    'Producto_Max_Licencias', 
    'Valor_Max_Licencias', 
    'Producto_Min_Licencias', 
    'Valor_Min_Licencias'
]

df_resumen[columnas_finales].to_csv('Resumen_Licencias.csv', index=False)
print("El archivo 'Resumen_Licencias.csv' ha sido generado.")