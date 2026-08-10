# Retrospectiva Sprint 4 y Cierre del Proyecto

## Objetivo

Documentar los hallazgos de la retrospectiva realizada al finalizar el Sprint 4 y el proyecto **novapay-bigdata**, identificando los aspectos positivos, oportunidades de mejora y compromisos acordados por el equipo para futuros proyectos académicos y profesionales relacionados con Big Data.

---

# Went Well

## 1. La arquitectura modular facilitó el desarrollo paralelo

La separación entre los módulos de limpieza, transformación, análisis, MongoDB, Power BI e interfaz web permitió que varios integrantes trabajaran simultáneamente sin generar conflictos importantes de integración.

**Impacto observado:**

- Menor cantidad de retrabajo.
- Mejor distribución de responsabilidades.
- Integración progresiva de componentes.

---

## 2. Las validaciones y pruebas permitieron detectar errores tempranamente

La ejecución de pruebas de integración Python-MongoDB, pruebas de rendimiento sobre MongoDB y pruebas E2E ayudó a validar que los resultados generados por cada componente eran consistentes.

**Impacto observado:**

- Mayor confianza en los resultados.
- Validación de la calidad de los datos.
- Confirmación del funcionamiento integral del pipeline.

---

## 3. El diseño previo del Dashboard Power BI redujo retrabajos

La definición temprana del modelo de datos, KPIs y visualizaciones permitió construir el dashboard de manera más rápida y consistente durante las fases finales.

**Impacto observado:**

- Menos cambios de diseño.
- Mayor alineación entre datos y visualizaciones.
- Entrega más rápida del componente analítico.

---

## 4. La documentación técnica se desarrolló paralelamente al proyecto

La construcción progresiva de la Wiki facilitó la consolidación final de la documentación y redujo el esfuerzo de reconstrucción técnica al final del Sprint.

**Impacto observado:**

- Mejor trazabilidad.
- Menor pérdida de conocimiento.
- Mayor facilidad para explicar la solución.

---

# Improvements

## 1. Configurar los entornos y credenciales desde etapas tempranas

La validación final se vio afectada por problemas de conectividad relacionados con MongoDB Atlas y diferencias entre entornos locales y remotos.

**Oportunidad de mejora:**

Definir y validar las configuraciones de entorno desde los primeros sprints.

---

## 2. Automatizar una mayor cantidad de pruebas

Aunque se implementaron pruebas importantes, parte de las validaciones continuaron dependiendo de ejecuciones manuales.

**Oportunidad de mejora:**

Automatizar completamente las pruebas E2E e incorporarlas al pipeline CI/CD.

---

## 3. Mantener sincronización continua entre código y documentación

Durante el proyecto surgieron casos donde algunos documentos conservaron nombres históricos o referencias anteriores.

**Oportunidad de mejora:**

Actualizar inmediatamente la documentación cada vez que se modifique una funcionalidad importante.

---

## 4. Incorporar monitoreo y registros de ejecución

La detección de errores dependió principalmente de la observación manual de la consola.

**Oportunidad de mejora:**

Agregar mecanismos de logging y trazabilidad operacional para facilitar diagnósticos.

---

# Action Items

| Acción | Responsable | Fecha Tentativa |
|----------|----------|----------|
| Implementar validaciones E2E automatizadas para futuros proyectos | Jeremik Gittens | Próximo proyecto académico |
| Definir y documentar variables de entorno desde el Sprint 1 | Alexis Castillo | Inicio del próximo proyecto |
| Crear plantilla base de Wiki reutilizable para futuros proyectos Big Data | Juan Solís | Próximo ciclo académico |
| Incorporar checklist obligatorio de documentación por sprint | Grethel Halphen | Próximo proyecto |
| Estandarizar diseño de dashboards y KPIs reutilizables | José Muñoz | Próximo proyecto |
| Evaluar uso de Docker para simplificar ambientes de desarrollo | Equipo Completo | Próximo proyecto |
| Incluir logging básico y métricas de ejecución en nuevos pipelines | Equipo Completo | Próximo proyecto |

---

# Lecciones Aprendidas

## Técnica

- Las decisiones basadas en métricas generan mejores resultados que las decisiones basadas en supuestos.
- Las pruebas de rendimiento permitieron identificar objetivamente el tamaño óptimo de carga para MongoDB.
- La modularización simplifica tanto el desarrollo como el mantenimiento.

---

## De Gestión

- La planificación mediante tareas e Issues facilitó el seguimiento del avance.
- Mantener responsables claros por funcionalidad redujo la ambigüedad.
- La documentación debe evolucionar junto con el código y no únicamente al finalizar el proyecto.

---

## De Equipo

- La colaboración entre áreas especializadas (ETL, MongoDB, Power BI, DevOps y Documentación) permitió completar un proyecto más sólido.
- La comunicación temprana de bloqueos técnicos ayudó a resolver problemas antes de afectar otras tareas.
- Las ceremonias de cierre permiten capturar conocimiento útil para futuros proyectos.

---

# Conclusión

El Sprint 4 permitió consolidar todos los componentes desarrollados durante el proyecto y completar un pipeline funcional de procesamiento, almacenamiento y visualización de datos transaccionales.

La retrospectiva permitió identificar prácticas exitosas que deben mantenerse, así como oportunidades de mejora relacionadas con automatización, configuración de entornos, observabilidad y sincronización documental.

Los compromisos definidos servirán como referencia para incrementar la calidad técnica y organizacional en futuros proyectos de Big Data desarrollados por el equipo.