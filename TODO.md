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
- [ ] T14 - Verificar que no hay rutas hardcodeadas en src/ y ejecutar pytest -v completo.
