# Plan de Gestión de Configuración - Sistema Delivery

## 1. Identificación de Elementos de Configuración (EC)
Se han identificado los siguientes artefactos bajo control de versiones:

| EC | Ubicación | Justificación de Control | Responsable |
| :--- | :--- | :--- | :--- |
| SRS_Delivery_v1.md | /docs/SRS/ | Define el alcance y reglas del negocio. | Analista / PO |
| settings.yaml | /config/ | Parámetros críticos y llaves de API. | DevOps |
| api_pedidos.py | /src/ | Lógica principal del sistema. | Desarrollador |
| test_entrega.py | /tests/ | Evidencia de cumplimiento de calidad. | QA / Dev |
| Quality_Model.md | /docs/Quality/ | Estándares de aceptación del producto. | QA Lead |
| Lifecycle_Impact.md | /docs/Lifecycle/ | Trazabilidad ante cambios (ej. 2FA). | Gestor GCS |
| CHANGELOG.md | / | Registro de la evolución del producto. | Desarrollador |
| README.md | / | Documentación técnica de inicio. | DevOps |

## 2. Línea Base (Baseline)
La primera línea base se establece como **v1.0**, la cual incluye la documentación inicial y la estructura del repositorio aprobada.