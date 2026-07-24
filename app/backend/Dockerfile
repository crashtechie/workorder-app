FROM fedora:44

RUN dnf update -y && dnf clean all
RUN dnf install -y \
    python3 \
    python3-pip \
    uv \
    gcc \
    && dnf clean all

WORKDIR /app/backend

COPY . .

RUN uv sync

EXPOSE 8000

CMD ["uv", "run", "python", "manage.py", "runserver", "0.0.0.0:8000"]