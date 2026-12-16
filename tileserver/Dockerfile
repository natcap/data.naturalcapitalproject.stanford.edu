# titiler 2.5.1, released 2026-12-04
FROM ghcr.io/developmentseed/titiler:2.5.1@sha256:c71447aad4d9fe3ad3917863c840f619cf70ca0fc9df9307a59e1989807fa576

COPY ./app /app

# As of titiler 2.3, the image runs as a nonroot user and its venv doesn't
# include pip, so we need to be root to bootstrap pip and install into it.
USER root
RUN python -m ensurepip && python -m pip install --no-cache-dir matplotlib aiocache[redis] pydantic-settings google-cloud-logging "gunicorn>=22"
USER nonroot

ENV HOST=0.0.0.0
ENV PORT=8000
ENV PYTHONPATH=/app

# CWD is /app
CMD python /app/main.py
