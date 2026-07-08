import pandas as pd

def auditar_dataset(ruta_archivo):
    print("Información del dataset original: ")
    df = pd.read_csv(ruta_archivo)
    
    filas, columnas = df.shape
    print(f"El dataset contiene {filas} registros distribuidos en {columnas} columnas")
    
    duplicados = df.duplicated().sum()
    if duplicados > 0:
        print(f"Hay {duplicados} filas duplicadas en el archivo")
    else:
        print("No se encontraron filas duplicadas exactas")
        
    nulos = df.isnull().sum()
    columnas_con_nulos = nulos[nulos > 0]
    
    if len(columnas_con_nulos) > 0:
        print("Tenemos datos faltantes en las siguientes columnas:")
        print(columnas_con_nulos)
    else:
        print("No hay valores nulos")
        
    print("\nTipos de datos originales en el archivo: ")
    print(df.dtypes)

#ejecutar la función de auditar dataset
ruta_escritorio = r"C:\Users\yeahu\Downloads\estimation+of+obesity+levels+based+on+eating+habits+and+physical+condition (1)\ObesityDataSet_raw_and_data_sinthetic.csv" #cambiar ruta dependiendo de donde tengan guardado el dataset en sus compus
auditar_dataset(ruta_escritorio)