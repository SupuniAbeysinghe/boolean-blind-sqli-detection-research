from flask import Flask, render_template, request, redirect, url_for, session
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

# CHANGE THIS IN REAL USE
app.secret_key = "super-secret-key-change-me"

# Update these values to match your local MySQL setup
DB_CONFIG = {
    "host": "phonestore-db",
    # "port": 3306,
    "user": "phonestore_user",
    "password": "phonestore_pass",  # set to your MySQL root password or other user
    "database": "phonestore",  
}


def get_db_connection():
    """
    Create and return a new MySQL database connection.
    Retries connection if database is not ready yet.
    """
    try:
        return mysql.connector.connect(**DB_CONFIG)
    except Error as e:
        print(f"Database connection error: {e}")
        raise


@app.route("/", methods=["GET"])
def home():
    """
    Home page showing all phones and a search bar.
    After login, this page also serves as the admin "Welcome Admin" view.
    Search is safe and uses a parameterized query.
    """
    if "username" not in session:
        # Before login, users should only see the login page.
        return redirect(url_for("login"))

    search_term = request.args.get("q", "").strip()

    products = []
    try:
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        

        if search_term:
            # SAFE, PARAMETERIZED QUERY (no SQL injection)
            cursor.execute(
                "SELECT id, name, price, description FROM products WHERE name LIKE %s",
                (f"%{search_term}%",),
            )
        else:
            cursor.execute(
                "SELECT id, name, price, description FROM products"
            )

        products = cursor.fetchall()
    except Error:
        # In a real app you might log the error; for this demo we just show empty list
        products = []
    finally:
        try:
            cursor.close()
            conn.close()
        except Exception:
            pass

    return render_template("home.html", products=products, search_term=search_term)


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        print("LOGIN POST RECEIVED")
        print("Username:", username)
        print("Password:", password)

        user = None
        try:
            conn = get_db_connection()
            cursor = conn.cursor(dictionary=True)

            # DEBUG: confirm which DB Flask is connected to
            cursor.execute("SELECT DATABASE() AS db, @@hostname AS host")
            db_info = cursor.fetchone()
            print("CONNECTED TO DB:", db_info)

            # INTENTIONALLY VULNERABLE QUERY
            query = (
                f"SELECT * FROM users "
                f"WHERE username='{username}' AND password='{password}'"
            )
            print("EXECUTING QUERY:", query)

            cursor.execute(query)
            user = cursor.fetchone()
            print("MATCHING USER:", user)

        except Error as e:
            print("DB ERROR:", e)
            user = None

        finally:
            try:
                cursor.close()
                conn.close()
            except Exception:
                pass

        if user:
            session["username"] = user["username"]
            return redirect(url_for("home"))
        else:
            error = "Invalid credentials"

    return render_template("login.html", error=error)



@app.route("/admin")
def admin_dashboard():
    """
    Legacy admin route. Redirects to the home page after login,
    which now contains the "Welcome Admin" content.
    """
    if "username" not in session:
        return redirect(url_for("login"))

    return redirect(url_for("home"))


@app.route("/logout")
def logout():
    """
    Log the user out and clear the session.
    """
    session.clear()
    return redirect(url_for("home"))


if __name__ == "__main__":
    # Do NOT enable debug mode if you want to avoid detailed error pages.
    app.run(host="0.0.0.0", port=5000)


