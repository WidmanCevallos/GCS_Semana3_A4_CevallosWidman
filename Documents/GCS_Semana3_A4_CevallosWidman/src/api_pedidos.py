import time

def procesar_pedido(id_usuario, monto):
    """
    Simula la creación de un pedido verificando métricas de calidad.
    """
    print(f"--- Iniciando pedido para usuario: {id_usuario} ---")
    
    # Simulación de métrica de eficiencia (debe ser < 3s)
    inicio = time.time()
    
    # Lógica de negocio
    time.sleep(1) # Simula procesamiento
    
    fin = time.time()
    tiempo_total = fin - inicio
    
    if tiempo_total <= 3:
        return {"status": "success", "msg": "Pedido creado", "latencia": tiempo_total}
    else:
        return {"status": "error", "msg": "Fuera de métrica de tiempo"}

def verificar_2fa(codigo_ingresado, codigo_real):
    """
    Simula la seguridad implementada en la Parte C del ciclo de vida.
    """
    if codigo_ingresado == codigo_real:
        print("Autenticación exitosa. Acceso concedido.")
        return True
    else:
        print("ERROR: Código 2FA incorrecto.")
        return False