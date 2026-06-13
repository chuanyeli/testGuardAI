def find_user(conn, user_id):
    query = f"SELECT * FROM users WHERE id = {user_id}"
    return conn.execute(query)


def load_profile(profile):
    try:
        return profile["name"]
    except Exception:
        return None
