# yCowboy UI

## Setup

```bash
uv sync
```

## Development

```bash
uv run python src/main.py
```

## Docker

```bash
docker build -t ycowboy-ui . --no-cache
docker run -it --rm --env-file .env -p 5001:5001 -v $(pwd):/ycowboy-ui ycowboy-ui bash
```
