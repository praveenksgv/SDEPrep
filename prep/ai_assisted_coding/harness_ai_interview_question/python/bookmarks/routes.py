from flask import Blueprint, jsonify, request

import models

bp = Blueprint("bookmarks", __name__)


def validate_bookmark(data):
    if not isinstance(data, dict):
        return "body must be a JSON object"
    for field in ("url", "title"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            return f"{field} is required"
    if not isinstance(data.get("description", ""), str):
        return "description must be a string"
    return None


@bp.get("/bookmarks")
def list_bookmarks():
    return jsonify(models.list_bookmarks())


@bp.get("/bookmarks/<int:bookmark_id>")
def get_bookmark(bookmark_id):
    bookmark = models.get_bookmark(bookmark_id)
    if bookmark is None:
        return jsonify(error="bookmark not found"), 404
    return jsonify(bookmark)


@bp.post("/bookmarks")
def create_bookmark():
    data = request.get_json(silent=True)
    error = validate_bookmark(data)
    if error:
        return jsonify(error=error), 400
    bookmark = models.create_bookmark(
        data["url"].strip(), data["title"].strip(), data.get("description", "")
    )
    return jsonify(bookmark), 201


@bp.put("/bookmarks/<int:bookmark_id>")
def update_bookmark(bookmark_id):
    data = request.get_json(silent=True)
    error = validate_bookmark(data)
    if error:
        return jsonify(error=error), 400
    bookmark = models.update_bookmark(
        bookmark_id, data["url"].strip(), data["title"].strip(), data.get("description", "")
    )
    if bookmark is None:
        return jsonify(error="bookmark not found"), 404
    return jsonify(bookmark)


@bp.delete("/bookmarks/<int:bookmark_id>")
def delete_bookmark(bookmark_id):
    if not models.delete_bookmark(bookmark_id):
        return jsonify(error="bookmark not found"), 404
    return "", 204


# ---------------------------------------------------------------------------
# Collections
# ---------------------------------------------------------------------------

def validate_collection(data):
    if not isinstance(data, dict):
        return "body must be a JSON object"
    if not isinstance(data.get("name"), str) or not data["name"].strip():
        return "name is required"
    if not isinstance(data.get("description", ""), str):
        return "description must be a string"
    return None


@bp.get("/collections")
def list_collections():
    return jsonify(models.list_collections())


@bp.get("/collections/<int:collection_id>")
def get_collection(collection_id):
    collection = models.get_collection(collection_id)
    if collection is None:
        return jsonify(error="collection not found"), 404
    collection["bookmarks"] = models.list_collection_bookmarks(collection_id)
    return jsonify(collection)


@bp.post("/collections")
def create_collection():
    data = request.get_json(silent=True)
    error = validate_collection(data)
    if error:
        return jsonify(error=error), 400
    collection = models.create_collection(
        data["name"].strip(), data.get("description", "")
    )
    return jsonify(collection), 201


@bp.put("/collections/<int:collection_id>")
def update_collection(collection_id):
    data = request.get_json(silent=True)
    error = validate_collection(data)
    if error:
        return jsonify(error=error), 400
    collection = models.update_collection(
        collection_id, data["name"].strip(), data.get("description", "")
    )
    if collection is None:
        return jsonify(error="collection not found"), 404
    return jsonify(collection)


@bp.delete("/collections/<int:collection_id>")
def delete_collection(collection_id):
    if not models.delete_collection(collection_id):
        return jsonify(error="collection not found"), 404
    return "", 204


# ---------------------------------------------------------------------------
# Collection bookmarks
# ---------------------------------------------------------------------------

@bp.get("/collections/<int:collection_id>/bookmarks")
def list_collection_bookmarks(collection_id):
    if models.get_collection(collection_id) is None:
        return jsonify(error="collection not found"), 404
    return jsonify(models.list_collection_bookmarks(collection_id))


@bp.post("/collections/<int:collection_id>/bookmarks")
def add_bookmark_to_collection(collection_id):
    if models.get_collection(collection_id) is None:
        return jsonify(error="collection not found"), 404
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not isinstance(data.get("bookmark_id"), int):
        return jsonify(error="bookmark_id is required and must be an integer"), 400
    if models.get_bookmark(data["bookmark_id"]) is None:
        return jsonify(error="bookmark not found"), 404
    result = models.add_bookmark_to_collection(collection_id, data["bookmark_id"])
    if result is None:
        return jsonify(error="bookmark already in collection"), 409
    return jsonify(result), 201


@bp.delete("/collections/<int:collection_id>/bookmarks/<int:bookmark_id>")
def remove_bookmark_from_collection(collection_id, bookmark_id):
    if not models.remove_bookmark_from_collection(collection_id, bookmark_id):
        return jsonify(error="bookmark not found in collection"), 404
    return "", 204


@bp.patch("/collections/<int:collection_id>/bookmarks/<int:bookmark_id>/move")
def move_bookmark_in_collection(collection_id, bookmark_id):
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not isinstance(data.get("position"), int):
        return jsonify(error="position is required and must be an integer"), 400
    if not models.move_bookmark_in_collection(collection_id, bookmark_id, data["position"]):
        return jsonify(error="bookmark not found in collection"), 404
    return jsonify(models.list_collection_bookmarks(collection_id))
