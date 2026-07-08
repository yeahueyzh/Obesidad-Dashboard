import pandas as pd
import numpy as np

def ejecutar_pipeline_transformacion(ruta_origen, ruta_destino):
    print("\n--- P I P E L I N E ---")
    
    df = pd.read_csv(ruta_origen)
    df_clean = df.copy()
    
    #eliminación de las 24 filas duplicadas
    print("\nSe eliminaron filas duplicadas")
    df_clean = df_clean.drop_duplicates()
    
    #remover espacios en blanco invisibles que se filtran en textos
    columnas_texto = df_clean.select_dtypes(include=['object', 'str']).columns
    for col in columnas_texto:
        df_clean[col] = df_clean[col].astype(str).str.strip()
        
    #corregir los decimales infinitos provocados por la generación de datos sintéticos
    df_clean['Age'] = df_clean['Age'].round(0).astype(int)
    df_clean['Height'] = df_clean['Height'].round(2)
    df_clean['Weight'] = df_clean['Weight'].round(1)
    df_clean['CH2O'] = df_clean['CH2O'].round(1)
    df_clean['FAF'] = df_clean['FAF'].round(1)
    df_clean['TUE'] = df_clean['TUE'].round(1)
    df_clean['FCVC'] = df_clean['FCVC'].round(0).astype(int)
    df_clean['NCP'] = df_clean['NCP'].round(0).astype(int)
    
    #calcular IMC
    print("Calculando el Indice de Masa Corporal (IMC)")
    df_clean['BMI'] = (df_clean['Weight'] / (df_clean['Height'] ** 2)).round(2)
    
    #variables binarias de texto a formato numérico (1/0)
    print("Mapeando variables binarias")
    columnas_binarias = ['family_history_with_overweight', 'FAVC', 'SMOKE', 'SCC']
    for col in columnas_binarias:
        df_clean[col] = df_clean[col].map({'yes': 1, 'no': 0})
        
    df_clean['Gender'] = df_clean['Gender'].map({'Female': 1, 'Male': 0})
    
    #transformación de variables ordinales manteniendo la lógica de frecuencia
    print("Transformando variables ordinales de hábitos")
    mapa_frecuencia = {'no': 0, 'Sometimes': 1, 'Frequently': 2, 'Always': 3}
    df_clean['CAEC'] = df_clean['CAEC'].map(mapa_frecuencia)
    df_clean['CALC'] = df_clean['CALC'].map(mapa_frecuencia)
    
    #aplicar one-hot encoding al medio de transporte
    print("Aplicando One-Hot Encoding a la variable MTRANS")
    df_clean = pd.get_dummies(df_clean, columns=['MTRANS'], prefix='MTRANS', dtype=int)
    
    #dejamos la columna objetivo al final
    columnas = [col for col in df_clean.columns if col != 'NObeyesdad'] + ['NObeyesdad']
    df_clean = df_clean[columnas]
    
    print(f"Guardando el dataset limpio en: {ruta_destino}")
    df_clean.to_csv(ruta_destino, index=False)
    print("Proceso completado, datos listos para la verificación")
    
    return df_clean

#rutas de entrada y salida
ruta_entrada = r"C:\Users\yeahu\Downloads\estimation+of+obesity+levels+based+on+eating+habits+and+physical+condition (1)\ObesityDataSet_raw_and_data_sinthetic.csv" #pongan la ruta en la q tiene el dataset original (copia de seguridad)
ruta_salida = r"C:\Users\yeahu\Downloads\ObesityDataSet_CLEAN.csv" #ruta donde quieren q se guarde el dataset tratado

df_procesado = ejecutar_pipeline_transformacion(ruta_entrada, ruta_salida)