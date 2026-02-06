FROM python:3.12

RUN pip install uv

WORKDIR /ycowboy-ui

COPY pyproject.toml ./

RUN uv sync

# docker build -t ycowboy-ui . --no-cache
# docker run -it --rm --env-file .env -p 5001:5001 -v $(pwd):/ycowboy-ui ycowboy-ui bash
