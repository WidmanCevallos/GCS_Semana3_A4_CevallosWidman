from src.api_pedidos import procesar_pedido, verificar_2fa

def test_calidad_eficiencia():
    # El sistema debe responder en menos de 3 segundos
    resultado = procesar_pedido("USER123", 50.0)
    assert resultado["latencia"] <= 3
    print("Prueba de Eficiencia: PASADA")

def test_seguridad_2fa():
    # Prueba que el sistema bloquea accesos no autorizados (Parte C)
    assert verificar_2fa("1234", "1234") == True
    assert verificar_2fa("0000", "1234") == False
    print("Prueba de Seguridad (2FA): PASADA")

# Ejecución manual de pruebas
if __name__ == "__main__":
    test_calidad_eficiencia()
    test_seguridad_2fa()