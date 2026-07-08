import pandas as pd

def validar_salida_datos(ruta_limpio, total_filas_esperadas):
    print("\nVerificación de integridad del dataset")
    df = pd.read_csv(ruta_limpio)
    alertas = 0
    
    # Validamos que tengamos exactamente las filas esperadas 
    if df.shape[0] != total_filas_esperadas:
        print(f"Error: El volumen cambió de forma imprevista, se esperaban {total_filas_esperadas} filas pero hay {df.shape[0]}")
        alertas += 1
    else:
        print("Prueba superada: El número total de registros es correcto (duplicados eliminados con éxito)")
        
    # Validamos si algún mapeo mal escrito introdujo nulos por error
    nulos_detectados = df.isnull().sum().sum()
    if nulos_detectados > 0:
        print(f"Error: Se detectaron {nulos_detectados} valores nulos imprevistos tras el proceso")
        alertas += 1
    else:
        print("Prueba superada: El dataset no contiene valores nulos residuales")
        
    # Validamos la columna que generamos
    if 'BMI' not in df.columns or df['BMI'].isnull().sum() > 0:
        print("Error: La columna calculada 'BMI' falló o está vacía")
        alertas += 1
    else:
        print("Prueba superada: La columna 'BMI' se calculó correctamente")
        
    print("\nResultado final:")
    if alertas == 0:
        print("Dataset validado y aprobado, cumple con el estándar de calidad")
    else:
        print(f"Dataset rechazado, se encontraron {alertas} problemas técnicos en la transformación")

#control de calidad esperando las 2087 filas reales
ruta_limpio = r"C:\Users\yeahu\Downloads\ObesityDataSet_CLEAN.csv" #ruta donde guardaron el dataset que termina en _CLEAN (o sea el limpio dx)
validar_salida_datos(ruta_limpio, total_filas_esperadas=2087)