from flasgger import Swagger
from flask import Flask, request, jsonify, make_response

app = Flask(__name__)
swagger = Swagger(app)

tv_shows = []
next_id = 1


def validate_tv_show(data):
    if not isinstance(data, dict):
        return (None, "Request body must be a JSON object.")

    title = data.get("title")
    genre = data.get("genre")
    year = data.get("year")
    rating = data.get("rating")

    if not title or not isinstance(title, str):
        return (None, "Title is required and must be a non-empty string.")

    if not genre or not isinstance(genre, str):
        return (None, "Genre is required and must be a non-empty string.")

    if year is None or not isinstance(year, int) or isinstance(year, bool):
        return (None, "Year is required and must be an integer.")

    if rating is None or not isinstance(rating, (int, float)) or isinstance(rating, bool):
        return (None, "Rating is required and must be a number.")

    clean_data = {
        "title": title,
        "genre": genre,
        "year": year,
        "rating": float(rating)
    }

    return (clean_data, None)


@app.route("/tv_shows", methods=["GET"])
def list_tv_shows():
    """
    Get all TV shows
    ---
    tags:
      - TV Shows
    responses:
      200:
        description: A list of TV shows
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
              title:
                type: string
              genre:
                type: string
              year:
                type: integer
              rating:
                type: number
    """
    return jsonify(tv_shows), 200


@app.route("/tv_shows", methods=["POST"])
def create_tv_show():
    """
    Create a new TV show
    ---
    tags:
      - TV Shows
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - title
            - genre
            - year
            - rating
          properties:
            title:
              type: string
            genre:
              type: string
            year:
              type: integer
            rating:
              type: number
    responses:
      201:
        description: TV show created
        schema:
          type: object
          properties:
            id:
              type: integer
            title:
              type: string
            genre:
              type: string
            year:
              type: integer
            rating:
              type: number
      400:
        description: Bad Request
        schema:
          type: object
          properties:
            error:
              type: string
            message:
              type: string
    """
    global next_id

    data = request.get_json() or {}
    clean, error = validate_tv_show(data)

    if error:
        return jsonify({"error": "Bad Request", "message": error}), 400

    show = {"id": next_id, **clean}
    tv_shows.append(show)
    next_id += 1

    return jsonify(show), 201


@app.route("/tv_shows/<int:show_id>", methods=["GET"])
def get_tv_show(show_id):
    """
    Get a TV show by ID
    ---
    tags:
      - TV Shows
    parameters:
      - in: path
        name: show_id
        type: integer
        required: true
        description: The ID of the TV show to retrieve
    responses:
      200:
        description: A single TV show
        schema:
          type: object
          properties:
            id:
              type: integer
            title:
              type: string
            genre:
              type: string
            year:
              type: integer
            rating:
              type: number
      404:
        description: TV show not found
        schema:
          type: object
          properties:
            error:
              type: string
            message:
              type: string
    """
    show = next((s for s in tv_shows if s["id"] == show_id), None)

    if show is None:
        return jsonify({"error": "Not Found", "message": "TV show not found"}), 404

    return jsonify(show), 200


@app.route("/tv_shows/<int:show_id>", methods=["PUT"])
def update_tv_show(show_id):
    """
    Replace a TV show by ID
    ---
    tags:
      - TV Shows
    parameters:
      - in: path
        name: show_id
        type: integer
        required: true
        description: The ID of the TV show to update
      - in: body
        name: body
        required: true
        schema:
          type: object
          required:
            - title
            - genre
            - year
            - rating
          properties:
            title:
              type: string
            genre:
              type: string
            year:
              type: integer
            rating:
              type: number
    responses:
      200:
        description: The updated TV show
        schema:
          type: object
          properties:
            id:
              type: integer
            title:
              type: string
            genre:
              type: string
            year:
              type: integer
            rating:
              type: number
      400:
        description: Validation error
        schema:
          type: object
          properties:
            error:
              type: string
            message:
              type: string
      404:
        description: TV show not found
        schema:
          type: object
          properties:
            error:
              type: string
            message:
              type: string
    """
    show = next((s for s in tv_shows if s["id"] == show_id), None)

    if show is None:
        return jsonify({"error": "Not Found", "message": "TV show not found"}), 404

    data = request.get_json() or {}
    clean, error = validate_tv_show(data)

    if error:
        return jsonify({"error": "Bad Request", "message": error}), 400

    show["title"] = clean["title"]
    show["genre"] = clean["genre"]
    show["year"] = clean["year"]
    show["rating"] = clean["rating"]

    return jsonify(show), 200


@app.route("/tv_shows/<int:show_id>", methods=["DELETE"])
def delete_tv_show(show_id):
    """
    Delete a TV show by ID
    ---
    tags:
      - TV Shows
    parameters:
      - in: path
        name: show_id
        type: integer
        required: true
        description: The ID of the TV show to delete
    responses:
      204:
        description: TV show deleted successfully
      404:
        description: TV show not found
        schema:
          type: object
          properties:
            error:
              type: string
            message:
              type: string
    """
    show = next((s for s in tv_shows if s["id"] == show_id), None)

    if show is None:
        return jsonify({"error": "Not Found", "message": "TV show not found"}), 404

    tv_shows.remove(show)
    return make_response("", 204)


if __name__ == "__main__":
    app.run(debug=True, port=5001)
