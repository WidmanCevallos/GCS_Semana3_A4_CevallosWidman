# Modelo de Calidad - ISO/IEC 25010

| Atributo | Definición | Métrica verificable | EC que lo soporta |
| :--- | :--- | :--- | :--- |
| **Eficiencia** | Rapidez de respuesta. | Tiempo de procesamiento de pedido ≤ 3s. | `/src`, `/config` |
| **Seguridad** | Protección de acceso. | Bloqueo de acceso tras 3 intentos fallidos de 2FA. | `api_pedidos.py` |
| **Mantenibilidad** | Facilidad de cambios. | Cobertura de pruebas unitarias ≥ 80%. | `/tests` |
| **Fiabilidad** | Estabilidad del sistema. | Disponibilidad del servicio (Uptime) de 99.9%. | `settings.yaml` |
| **Usabilidad** | Facilidad de uso. | Registro de usuario completado en máximo 5 minutos. | `SRS_Delivery_v1.md` |
| **Portabilidad** | Adaptabilidad. | Ejecución exitosa en entornos Docker. | `Dockerfile` (Raíz) |

**Métricas Estrella:**
1. **Latencia de Pedido:** Debe ser menor a 3 segundos para garantizar satisfacción.
2. **Integridad de Datos:** Verificación de 2FA obligatoria para operaciones financieras.