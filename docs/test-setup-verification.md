# Verificación de protección de rama `main`

Este archivo se añade como parte de la prueba del criterio de aceptación:

> Se verifica creando una rama de prueba `feature/test-setup` y abriendo un MR que no puede mergearse sin revisión.

Si estás viendo este archivo en un Merge Request hacia `main`, el objetivo es confirmar que:

- No se pudo hacer push directo a `main`.
- El MR requiere al menos 1 aprobación antes de poder fusionarse.
