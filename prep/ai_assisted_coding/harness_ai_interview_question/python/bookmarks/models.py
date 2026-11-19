from db import get_conn


def list_bookmarks():
    with get_conn() as conn:
        rows = conn.execute("SELECT * FROM bookmarks ORDER BY id").fetchall()
    return [dict(r) for r in rows]


def get_bookmark(bookmark_id):
    with get_conn() as conn:
        row = conn.execute("SELECT * FROM bookmarks WHERE id = ?", (bookmark_id,)).fetchone()
    return dict(row) if row else None


def create_bookmark(url, title, description=""):
    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO bookmarks (url, title, description) VALUES (?, ?, ?)",
            (url, title, description),
        )
        bookmark_id = cur.lastrowid
    return get_bookmark(bookmark_id)


def update_bookmark(bookmark_id, url, title, description):
    with get_conn() as conn:
        cur = conn.execute(
            "UPDATE bookmarks SET url = ?, title = ?, description = ? WHERE id = ?",
            (url, title, description, bookmark_id),
        )
        if cur.rowcount == 0:
            return None
    return get_bookmark(bookmark_id)


def delete_bookmark(bookmark_id):
    with get_conn() as conn:
        cur = conn.execute("DELETE FROM bookmarks WHERE id = ?", (bookmark_id,))
    return cur.rowcount > 0


# ---------------------------------------------------------------------------
# Collections
# ---------------------------------------------------------------------------

def list_collections():
    with get_conn() as conn:
        rows = conn.execute("SELECT * FROM collections ORDER BY id").fetchall()
    return [dict(r) for r in rows]


def get_collection(collection_id):
    with get_conn() as conn:
        row = conn.execute(
            "SELECT * FROM collections WHERE id = ?", (collection_id,)
        ).fetchone()
    return dict(row) if row else None


def create_collection(name, description=""):
    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO collections (name, description) VALUES (?, ?)",
            (name, description),
        )
        collection_id = cur.lastrowid
    return get_collection(collection_id)


def update_collection(collection_id, name, description):
    with get_conn() as conn:
        cur = conn.execute(
            "UPDATE collections SET name = ?, description = ? WHERE id = ?",
            (name, description, collection_id),
        )
        if cur.rowcount == 0:
            return None
    return get_collection(collection_id)


def delete_collection(collection_id):
    with get_conn() as conn:
        cur = conn.execute("DELETE FROM collections WHERE id = ?", (collection_id,))
    return cur.rowcount > 0


# ---------------------------------------------------------------------------
# Collection bookmarks
# ---------------------------------------------------------------------------

def list_collection_bookmarks(collection_id):
    """Return bookmarks in the collection ordered by position."""
    with get_conn() as conn:
        rows = conn.execute(
            """
            SELECT b.*
            FROM bookmarks b
            JOIN collection_bookmarks cb ON cb.bookmark_id = b.id
            WHERE cb.collection_id = ?
            ORDER BY cb.position
            """,
            (collection_id,),
        ).fetchall()
    return [dict(r) for r in rows]


def add_bookmark_to_collection(collection_id, bookmark_id):
    """Add a bookmark to a collection, appended at the end.

    Returns the new collection_bookmarks row, or None if the pair already exists.
    Raises sqlite3.IntegrityError if either FK is invalid.
    """
    with get_conn() as conn:
        row = conn.execute(
            "SELECT COALESCE(MAX(position), 0) + 1 FROM collection_bookmarks WHERE collection_id = ?",
            (collection_id,),
        ).fetchone()
        next_position = row[0]
        cur = conn.execute(
            "INSERT OR IGNORE INTO collection_bookmarks (collection_id, bookmark_id, position) VALUES (?, ?, ?)",
            (collection_id, bookmark_id, next_position),
        )
        if cur.lastrowid == 0:
            return None  # already exists (UNIQUE constraint fired)
        cb_id = cur.lastrowid
        result = conn.execute(
            "SELECT * FROM collection_bookmarks WHERE id = ?", (cb_id,)
        ).fetchone()
    return dict(result)


def remove_bookmark_from_collection(collection_id, bookmark_id):
    """Remove a bookmark from a collection. Returns True if a row was deleted."""
    with get_conn() as conn:
        cur = conn.execute(
            "DELETE FROM collection_bookmarks WHERE collection_id = ? AND bookmark_id = ?",
            (collection_id, bookmark_id),
        )
    return cur.rowcount > 0


def move_bookmark_in_collection(collection_id, bookmark_id, new_position):
    """Move a bookmark to new_position (1-based) within the collection.

    Returns True on success, False if the pair doesn't exist.
    Positions of other rows are adjusted to keep them contiguous.
    """
    with get_conn() as conn:
        row = conn.execute(
            "SELECT position FROM collection_bookmarks WHERE collection_id = ? AND bookmark_id = ?",
            (collection_id, bookmark_id),
        ).fetchone()
        if row is None:
            return False

        old_position = row["position"]

        total = conn.execute(
            "SELECT COUNT(*) FROM collection_bookmarks WHERE collection_id = ?",
            (collection_id,),
        ).fetchone()[0]

        # Clamp new_position to valid range
        new_position = max(1, min(new_position, total))

        if old_position == new_position:
            return True

        if old_position < new_position:
            # Moving down: shift rows between old+1 and new down by 1
            conn.execute(
                """
                UPDATE collection_bookmarks
                SET position = position - 1
                WHERE collection_id = ?
                  AND position > ? AND position <= ?
                """,
                (collection_id, old_position, new_position),
            )
        else:
            # Moving up: shift rows between new and old-1 up by 1
            conn.execute(
                """
                UPDATE collection_bookmarks
                SET position = position + 1
                WHERE collection_id = ?
                  AND position >= ? AND position < ?
                """,
                (collection_id, new_position, old_position),
            )

        conn.execute(
            "UPDATE collection_bookmarks SET position = ? WHERE collection_id = ? AND bookmark_id = ?",
            (new_position, collection_id, bookmark_id),
        )
    return True
