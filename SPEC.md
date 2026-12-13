# TODO.md — Plan Atomico TDD

- [ ] T01 - Crear carpetas src/app, src/app/static, tests y data (con .gitkeep), mas __init__.py en src/app y tests.
- [ ] T02 - Crear pyproject.toml con dependencias y pytest configurado (pythonpath = ["src"], testpaths = ["tests"]).
- [ ] T03 - Crear .env.example con APP_ENV=dev, DATABASE_PATH=./data/app.db, HOST=127.0.0.1 y PORT=8000.
- [ ] T04 - Crear tests/conftest.py (SQLite en tmp_path) y tests/test_health_and_api.py con test para GET /health -> 200 {"status": "ok"}.
- [ ] T05 - Crear src/app/config.py leyendo APP_ENV y DATABASE_PATH con valores por defecto portables.
- [ ] T06 - Crear src/app/db.py con get_connection(db_path) e init_db(db_path) creando tabla items (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, created_at TEXT NOT NULL).
- [ ] T07 - Crear src/app/models.py con ItemCreate (title str no vacio, max 120 chars) e ItemOut (id int, title str, created_at str).
- [ ] T08 - Crear src/app/main.py con FastAPI y GET /health devolviendo {"status": "ok"}.
- [ ] T09 - Anadir tests en tests/test_health_and_api.py para POST /api/items (201) y GET /api/items (200).
- [ ] T10 - Implementar POST /api/items y GET /api/items en src/app/routes.py y conectarlo en src/app/main.py.
- [ ] T11 - Anadir test e implementar DELETE /api/items/{item_id} (200/204 si existe, 404 si no existe).
- [ ] T12 - Anadir test de validacion 422 y aislamiento de base de datos entre rutas distintas.
- [ ] T13 - Crear src/app/static/index.html con formulario, listado y borrado conectados a /api/items y servido en GET /.
- [ ] T14 - Verificar que no hay rutas hardcodeadas en src/ y
Set-Location -Path "C:\Users\FranD3V\Documents\Proyectos\aiA"

@'
# SPEC.md — Especificacion Tecnica Estricta

## 1. Entorno y Portabilidad (Windows -> Linux)
- Desarrollo inicial en Windows y despliegue objetivo en Linux.
- Usar siempre pathlib.Path y variables de entorno (.env / os.getenv).
- Codificacion UTF-8 y saltos de linea LF.

## 2. Stack y Versiones Permitidas
- Python 3.11 o 3.12.
- fastapi (>=0.110,<1.0), uvicorn (>=0.29,<1.0), pydantic (>=2.6,<3.0).
- sqlite3 (biblioteca estandar), ruta via DATABASE_PATH (por defecto ./data/app.db).
- Frontend HTML5 + CSS + JS vanilla servido desde FastAPI.
- pytest (>=8.0,<9.0) y httpx (>=0.27,<1.0).

## 3. Reglas Anti-Bloqueo para el Agente
- Usar solo los paquetes indicados.
- Modificar solo los archivos necesarios para la tarea activa.
- Ejecutar pytest -v tras cada tarea antes de marcar [x] en TODO.md.
