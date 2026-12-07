# TV Shows API

An in-memory Flask + Swagger (`flasgger`) CRUD REST API for managing TV shows with input validation and OpenAPI documentation.

## Endpoints

| Method | Path | Description |
|---|---|---|
| `GET` | `/tv_shows` | List all TV shows |
| `POST` | `/tv_shows` | Create a new TV show (`title`, `genre`, `year`, `rating`) |
| `GET` | `/tv_shows/<show_id>` | Retrieve a TV show by ID |
| `PUT` | `/tv_shows/<show_id>` | Replace an existing TV show's fields |
| `DELETE` | `/tv_shows/<show_id>` | Delete a TV show by ID |

Interactive Swagger documentation is available at `/apidocs` when running the server.

## Setup & Run

```bash
pip install flask flasgger
python app.py
```
