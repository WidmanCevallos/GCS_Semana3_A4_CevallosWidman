# Análisis de Impacto de Cambio - Implementación de 2FA

**Cambio solicitado:** Agregar Autenticación de Dos Factores para la seguridad del repartidor.

| Fase | ¿Qué cambia? | EC afectados | Riesgo si no se controla | Evidencia de Validación |
| :--- | :--- | :--- | :--- | :--- |
| **Requisitos** | Se añade el flujo de seguridad 2FA. | `SRS_Delivery_v1.md` | Ambigüedad en la implementación. | Checklist de revisión |
| **Diseño/Config** | Se agregan parámetros de API de SMS. | `settings.yaml` | Fallo en la conexión con el proveedor. | Captura de logs |
| **Implementación** | Código de validación de identidad. | `api_pedidos.py` | Vulnerabilidades de bypass. | Code Review |
| **Pruebas** | Test de ingreso con código erróneo. | `test_entrega.py` | Acceso no autorizado a fondos. | Reporte de ejecución |

**Conclusión:** Sin control de GCS, este cambio podría romper la compatibilidad con versiones anteriores o dejar brechas de seguridad críticas.