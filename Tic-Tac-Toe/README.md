# Tic-Tac-Toe

A two-player browser game with a Python and FastAPI backend. I vibe-coded the frontend with AI using plain HTML, CSS, and JavaScript. FastAPI serves both the game page and the API.

## Run with Docker Compose

From the `Tic-Tac-Toe` directory, run:

```bash
docker compose up --build
```

Open [the game](http://localhost:8000/) or [the API docs](http://localhost:8000/docs). If port 8000 is busy, run `PORT=8080 docker compose up --build` and open [port 8080](http://localhost:8080/).

Run `docker compose down` to stop the app. Games live in memory and reset when the server restarts.
