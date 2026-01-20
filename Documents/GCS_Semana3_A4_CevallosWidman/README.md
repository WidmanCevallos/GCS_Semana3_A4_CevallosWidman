# Sistema de Gestión de Delivery - GCS

Este repositorio contiene la estructura y gestión de configuración para un mini-sistema de Delivery, enfocado en el cumplimiento de métricas de calidad y trazabilidad.

## Estructura del Proyecto
- `/docs`: Documentación de requisitos, calidad e impacto.
- `/src`: Código fuente (Lógica de pedidos y seguridad).
- `/tests`: Pruebas de validación de métricas.
- `/config`: Archivos de configuración del sistema.

## Cómo ejecutar las pruebas
Para validar que el sistema cumple con el modelo de calidad definido en `/docs/Quality/`, ejecuta:
```bash
python tests/test_entrega.py