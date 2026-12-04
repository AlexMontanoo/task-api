# Task API

![CI/CD](https://github.com/AlexMontanoo/task-api/actions/workflows/ci.yml/badge.svg)

API REST de tareas hecha con Flask, dockerizada y con un pipeline CI/CD en GitHub Actions que corre tests en cada Pull Request y publica la imagen en Docker Hub cuando el código llega a `main`.

## Tecnologías

- **Python 3.12** y **Flask**: la API
- **pytest**: tests automáticos
- **Docker**: contenedor de la aplicación
- **GitHub Actions**: pipeline CI/CD
- **Docker Hub**: registro de la imagen
- **Bash**: script de healthcheck

## Endpoints

| Método | Ruta | Descripción | Respuesta |
|---|---|---|---|
| GET | `/health` | Estado de la API | `200` |
| GET | `/tasks` | Lista de tareas | `200` |
| POST | `/tasks` | Crea una tarea (requiere `title`) | `201` / `400` |

### Ejemplos

```bash
# Estado de la API
curl localhost:5000/health

# Ver tareas
curl localhost:5000/tasks

# Crear tarea
curl -X POST -H "Content-Type: application/json" \
  -d '{"title": "Aprender Terraform"}' localhost:5000/tasks
```

## Cómo correrlo

### Con Docker (recomendado)

```bash
docker pull picza/task-api:latest
docker run -d -p 5000:5000 --name task-api picza/task-api:latest
```

O construyendo la imagen local:

```bash
docker build -t task-api .
docker run -d -p 5000:5000 --name task-api task-api
```

### Local

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 app/main.py
```

## Tests

```bash
python3 -m pytest -v
```

## Pipeline CI/CD

El workflow `.github/workflows/ci.yml` tiene dos jobs:

```
PR o push a main ──> test (pytest)
                        │ si pasa y es main
                        ▼
                     build-and-push ──> Docker Hub
```

- **test**: instala dependencias y corre los tests. Se ejecuta en cada Pull Request y en cada push a `main`.
- **build-and-push**: construye la imagen y la sube a Docker Hub con las etiquetas `latest` y el SHA del commit. Solo corre en `main` y si los tests pasaron (`needs: test`).
- Las credenciales de Docker Hub se manejan con **GitHub Secrets**.
- También se puede ejecutar manualmente (`workflow_dispatch`).

Imagen publicada: [picza/task-api en Docker Hub](https://hub.docker.com/r/picza/task-api)

## Healthcheck

Script de bash que verifica si la API responde. Sale con código `0` si está arriba y `1` si no responde.

```bash
./scripts/healthcheck.sh                        # revisa localhost:5000
./scripts/healthcheck.sh http://otro-host:5000  # revisa otro host
```

## Estructura

```
task-api/
├── .github/workflows/ci.yml   # pipeline CI/CD
├── app/main.py                # API Flask
├── tests/test_main.py         # tests con pytest
├── scripts/healthcheck.sh     # healthcheck en bash
├── Dockerfile
├── .dockerignore
├── requirements.txt
└── README.md
```

## Autor

**Alex Montaño**: [GitHub](https://github.com/AlexMontanoo)
