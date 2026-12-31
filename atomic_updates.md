# Atomic updates: why some votes go missing

## The bug: read, add one, write
If concurrent requests both read the same old count and then write an incremented value, one vote can be lost.

## The fix: let the database add one
```python
cur = conn.execute("UPDATE items SET votes = votes + 1 WHERE id = ?", (item_id,))
if cur.rowcount == 0:
    return jsonify({"error": "Coffee not found."}), 404
```
SQLite performs the increment as one atomic update. The application uses a 10-second connection timeout so waiting writers can complete.

## Prove it
Run `python check_votes.py` while the Flask server is running. The checker sends 100 concurrent votes and verifies that every vote is counted.
