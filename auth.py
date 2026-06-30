import bcrypt

from database import connection, cursor

# ==========================
# Register User
# ==========================

def register_user(username, email, password):

    cursor.execute(
        "SELECT * FROM users WHERE username=%s OR email=%s",
        (username, email)
    )

    if cursor.fetchone():
        return "Username or Email already exists."

    hashed_password = bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    )

    cursor.execute(
        """
        INSERT INTO users(username,email,password)
        VALUES(%s,%s,%s)
        """,
        (
            username,
            email,
            hashed_password.decode()
        )
    )

    connection.commit()

    return "Registration Successful"

# ==========================
# Login User
# ==========================

def login_user(username, password):

    cursor.execute(
        "SELECT * FROM users WHERE username=%s",
        (username,)
    )

    user = cursor.fetchone()

    if not user:
        return None

    stored_password = user[3]

    if bcrypt.checkpw(
        password.encode(),
        stored_password.encode()
    ):
        return user

    return None

# ==========================
# Check Existing User
# ==========================

def user_exists(username, email):

    cursor.execute(
        "SELECT * FROM users WHERE username=%s OR email=%s",
        (username, email)
    )

    return cursor.fetchone()

# ==========================
# Password Validation
# ==========================

def validate_password(password):

    if len(password) < 8:
        return False

    if len(password) > 12:
        return False

    return True