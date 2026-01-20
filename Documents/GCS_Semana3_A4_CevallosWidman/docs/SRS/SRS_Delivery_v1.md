# Especificación de Requisitos de Software (SRS) - Delivery App

## 1. Propósito
Definir los requisitos funcionales y no funcionales para el sistema de gestión de pedidos y repartos.

## 2. Requisitos Funcionales
- **RF01:** El sistema permitirá a los usuarios crear un pedido indicando monto y dirección.
- **RF02:** El sistema validará la identidad del repartidor mediante un código de 2 factores (2FA) antes de permitir cobros.

## 3. Requisitos No Funcionales (Métricas de Calidad)
- **RNF01 (Eficiencia):** El procesamiento de un pedido no debe superar los 3 segundos.
- **RNF02 (Seguridad):** Toda transacción debe estar protegida por protocolos de autenticación verificables.