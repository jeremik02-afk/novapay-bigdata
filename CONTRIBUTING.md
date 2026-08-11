# Guía de Contribución — novapay-bigdata

Este documento define los estándares de código, el flujo de ramas (branching) y las convenciones de commits para el proyecto de pipeline de Big Data de NovaPay. Todos los miembros del equipo deben seguir estas reglas para poder escribir código y gestionar el repositorio de manera consistente, sin tener que volver a discutir las convenciones en cada merge request.

## 1. Convenciones de Nomenclatura

Todos los nombres de archivos, carpetas, clases, funciones y variables se escriben en inglés, sin importar el idioma usado en los comentarios o la documentación.

| Elemento               | Convención                                    | Ejemplo                                    |
| ---------------------- | ---------------------------------------------- | ------------------------------------------- |
| Nombres de archivo     | `snake_case.py`                                | `generate_dataset.py`, `load_batches.py`        |
| Nombres de carpeta     | minúsculas                                     | `src/`, `data/`, `mongo/`, `powerbi/`        |
| Clases                 | `PascalCase`                                   | `MongoLoader`, `MongoIndex`          |
| Funciones / métodos    | `snake_case`, verbo + sustantivo               | `remove_duplicates()`, `initial_inspection()`      |
| Variables              | `snake_case`, descriptivas (nunca `x`, `df1`, `tmp`) | `clean_df`, `channel_summary`         |
| Constantes             | `UPPER_SNAKE_CASE`                             | `MONGO_URI`, `BATCH_SIZE`                 |
| Booleanos              | prefijo `is_` / `has_`                         | `is_high_value_transaction`                  |
| Ramas                  | `kebab-case`                                   | `feature/mongo-connect`               |

**Nota:** las columnas del CSV original (fecha, monto, provincia, etc.) provienen de los datos operativos reales de NovaPay en español, y se mantienen tal cual al leerlas del archivo crudo. La nomenclatura en inglés aplica al código que escribimos alrededor de ellas (funciones, variables, nuevos campos derivados en el código).

## 2. Flujo de Ramas (Branching)

### Ramas protegidas

- **main** — rama de producción / estado siempre desplegable. **Protegida.**
- **develop** — rama de integración, donde se juntan todas las funcionalidades antes de pasar a `main`. **Protegida.**

🔒 En las ramas protegidas **no se permite**:
- Hacer push directo.
- Hacer merge local (el merge siempre se hace desde la interfaz web de GitLab, vía Merge Request).

### Tipos de rama de trabajo

- **feature/\<descripción\>** — nueva funcionalidad (p. ej. `feature/quarter-column`, `feature/mongo-schema`).
- **fix/\<descripción\>** — corrección de errores menores (p. ej. `fix/negative-amount-handling`). Equivalente a `bugfix/*`.
- **hotfix/\<descripción\>** — corrección urgente directamente sobre `main`, para errores críticos ya en producción (p. ej. `hotfix/payment-failure`).

Los nombres de rama son cortos, en kebab-case (minúsculas, guiones medios, sin espacios), y describen el cambio — no a la persona ni solo el número de tarea (`feature/t2-enrichment` es aceptable si va acompañado de una breve descripción, pero `feature/juan` no lo es).

### Flujo estándar (feature / fix)

1. Actualizar `develop` antes de empezar:
   ```
   git checkout develop
   git pull origin develop
   ```
2. Crear la rama de trabajo:
   ```
   git checkout -b feature/nombre-funcionalidad
   ```
3. Trabajar y hacer commits pequeños y frecuentes (ver formato en la sección 3).
4. Subir la rama al remoto:
   ```
   git push origin feature/nombre-funcionalidad
   ```
5. Abrir un Merge Request con **base `develop`** y **compare `feature/nombre-funcionalidad`**.
6. Atender comentarios de revisión si los hay:
   ```
   git add .
   git commit -m "fix(scope): aplicar cambios solicitados en revisión"
   git push
   ```
7. Una vez aprobado, el merge hacia `develop` se hace desde la interfaz web — nunca en local.
8. Eliminar la rama después del merge.

### Flujo de publicación (release: develop → main)

Cuando el proyecto está listo para producción / entrega:
1. Crear un Merge Request desde `develop` hacia `main`.
2. Revisión final.
3. Merge aprobado.
4. Deploy.

### Flujo de corrección urgente (hotfix)

Si aparece un error crítico ya en producción:
1. Crear la rama desde `main`:
   ```
   git checkout main
   git pull origin main
   git checkout -b hotfix/descripcion-error
   ```
2. Corregir y confirmar el cambio:
   ```
   git add .
   git commit -m "fix: corregir error crítico en producción"
   git push origin hotfix/descripcion-error
   ```
3. Abrir un MR de `hotfix/descripcion-error` hacia `main`.
4. **Importante:** después de aprobar y fusionar el hotfix en `main`, abrir también un MR de `main` hacia `develop` para mantener ambas ramas sincronizadas.

## 3. Formato de los Mensajes de Commit

```
type(scope): descripción en español
```

**Tipos permitidos:** `feat`, `fix`, `docs`, `chore`, `refactor`, `test`

**Ejemplos:**
- `feat(cleaning): agregar función remove_duplicates`
- `fix(mongo): corregir orden de campos en índice compuesto`
- `docs: agregar CONTRIBUTING.md con estándares de código`
- `refactor(pipeline): separar la lógica de inspección en su propia función`

**Reglas:**
- El tipo (`feat`, `fix`, `docs`, etc.) siempre se escribe en inglés, tal como aparece en la lista de tipos permitidos.
- La descripción se escribe en español, en modo imperativo ("agregar", no "agregado" ni "agrega").
- El scope entre paréntesis es opcional pero recomendado cuando el cambio afecta un módulo específico (cleaning, mongo, powerbi, ci).
- Un cambio lógico por commit — nada de "cambios varios" o "commit final" que agrupe toda la tarea.

## 4. Proceso de Revisión

- Todos los cambios se integran mediante un **Merge Request (MR)**, nunca se hace push directo a `main` ni a `develop` (ambas ramas están protegidas).
- El MR de una rama `feature/*` o `fix/*` siempre se abre contra `develop`, nunca directamente contra `main` (excepto los hotfix, que van directo a `main`).
- Todo MR requiere la aprobación de **al menos 2 miembros del equipo** antes de fusionarse.
- La descripción del MR debe indicar a qué tarea/ítem del examen corresponde (p. ej. "Implements 1b — remove duplicates").
- Los revisores verifican: si se siguen las convenciones de nomenclatura anteriores, si el script sigue funcionando de principio a fin, y si el historial de commits es descriptivo.
- El revisor puede aprobar, solicitar cambios o dejar comentarios. Si se solicitan cambios, se corrigen, se suben con un nuevo commit y el MR se actualiza automáticamente.
- El merge final siempre se realiza desde la interfaz web (GitHub/GitLab) — nunca en local.
- Después de fusionar, la rama de trabajo se elimina.

## 5. Archivos y carpetas ignorados por Git

El proyecto utiliza `.gitignore` para evitar subir archivos locales, temporales, credenciales y archivos generados automáticamente.

### Entorno virtual

Cada integrante debe tener su propio entorno virtual. La carpeta no se sube al repositorio.

- `.venv/`
- `venv/`

### Variables de entorno

El archivo `.env` contiene variables de configuración y credenciales locales, por lo que **nunca debe subirse al repositorio**.

- `.env`

Cada integrante debe crear su propio archivo `.env` de manera local.

### Datos y resultados

Los archivos dentro de las carpetas `data/` y `output/` son de uso local y no se suben al repositorio.

- `data/*`
- `output/*`

Las carpetas se mantienen en el repositorio mediante archivos `.gitkeep` cuando sea necesario.

---

## 6. Checklist Antes de Abrir un MR

- [ ] Los nombres de archivos, clases, funciones y variables están en inglés y siguen las convenciones anteriores.
- [ ] El nombre de la rama sigue el formato `feature/<descripción>`, `fix/<descripción>` o `hotfix/<descripción>`.
- [ ] La rama está actualizada respecto a `develop` (o `main`, en caso de hotfix) antes de abrir el MR.
- [ ] Los mensajes de commit siguen el formato `type(scope): descripción` (tipo en inglés, descripción en español).
- [ ] El MR apunta a la rama correcta (`develop` para feature/fix, `main` solo para hotfix).
- [ ] Se solicitó la revisión de al menos 2 miembros del equipo.
- [ ] El código fue probado y funciona correctamente antes de abrir el MR.
- [ ] El MR indica la tarea o ítem del examen que implementa.