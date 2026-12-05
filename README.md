# Limpopo Oncology Clinic website

This is a static, multi-page website. `build.py` generates the deployable files in `dist/` from the HTML template and assets in `assets/`. The Docker image builds those files and serves them with Nginx on port 8080.

## Run with Docker Compose

```sh
docker compose up --build -d
```

Open `http://localhost:8080`. To use another host port, run `PORT=8081 docker compose up --build -d`.

Check the service with `docker compose ps` and `docker compose logs website`. Stop it with `docker compose down`.

## Build without Docker

```sh
python3 build.py
```

Serve `dist/` from a static web server. The page routes are `/`, `/care/`, `/patients/`, `/clinic/`, `/radcare/` and `/contact/`.
