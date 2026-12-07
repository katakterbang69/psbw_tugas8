from datetime import timedelta
from functools import wraps
from flask import (
    Flask,
    abort,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from flask_jwt_extended import (
    JWTManager,
    create_access_token,
    get_jwt,
    get_jwt_identity,
    jwt_required,
)
from werkzeug.security import check_password_hash, generate_password_hash
from config import Config

app = Flask(__name__)
app.config.from_object(Config)
app.config["JWT_ACCESS_TOKEN_EXPIRES"] = timedelta(hours=1)

jwt = JWTManager(app)

USERS = {
    "admin": {
        "password": generate_password_hash("admin123"),
        "role": "admin",
        "nama": "Admin Akademik / Portofolio",
    },
    "pelanggan": {
        "password": generate_password_hash("pelanggan123"),
        "role": "pelanggan",
        "nama": "Mahasiswa / Pengunjung",
    },
}

DATA_NILAI_AWAL = [
    {"kode": "MK101", "nama": "Pemrograman Berorientasi Objek", "sks": 3, "angka": 88, "huruf": "A"},
    {"kode": "MK102", "nama": "Basis Data & Keamanan", "sks": 3, "angka": 85, "huruf": "A"},
    {"kode": "MK103", "nama": "Sistem Informasi Enterprise", "sks": 3, "angka": 80, "huruf": "AB"},
    {"kode": "MK104", "nama": "Interaksi Manusia & Komputer", "sks": 2, "angka": 78, "huruf": "AB"},
]


def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if "username" not in session:
            flash("Silakan login dahulu.", "warning")
            return redirect(url_for("login"))
        return f(*args, **kwargs)

    return wrapper


def role_required(*roles):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            if session.get("role") not in roles:
                abort(403)
            return f(*args, **kwargs)

        return wrapper

    return decorator


@app.route("/")
@login_required
def index():
    return render_template(
        "index.html",
        username=session.get("username"),
        role=session.get("role"),
        nama=session.get("nama"),
    )


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        user = USERS.get(username)

        if user and check_password_hash(user["password"], password):
            session.clear()
            session["username"] = username
            session["role"] = user["role"]
            session["nama"] = user["nama"]
            flash("Login berhasil.", "success")
            return redirect(url_for("index"))

        flash("Username atau password salah", "danger")

    return render_template("partials/login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("Anda telah logout.", "info")
    return redirect(url_for("login"))


@app.route("/profil")
@login_required
def profil():
    return render_template(
        "partials/profil.html",
        username=session.get("username"),
        role=session.get("role"),
        nama=session.get("nama"),
    )


@app.post("/ubah-nilai")
@login_required
@role_required("admin")
def ubah_nilai_admin():
    payload = request.get_json(silent=True) or {}
    return jsonify({"status": "ok", "updated_by": session.get("username"), "data": payload}), 200


@app.post("/api/login")
def api_login():
    data = request.get_json(silent=True) or {}
    username = data.get("username", "")
    password = data.get("password", "")
    user = USERS.get(username)

    if not user or not check_password_hash(user["password"], password):
        return jsonify({"msg": "Login gagal"}), 401

    token = create_access_token(
        identity=username,
        additional_claims={"role": user["role"], "nama": user["nama"]},
    )
    return jsonify({"access_token": token, "role": user["role"]}), 200


@app.get("/api/nilai")
@jwt_required()
def api_nilai():
    identity = get_jwt_identity()
    claims = get_jwt()
    return jsonify(
        {
            "user": identity,
            "role": claims.get("role"),
            "transkrip": DATA_NILAI_AWAL,
        }
    ), 200


@app.get("/api/profil")
@jwt_required()
def api_profil():
    identity = get_jwt_identity()
    claims = get_jwt()
    return jsonify({"username": identity, "role": claims.get("role")}), 200


@app.errorhandler(403)
def forbidden(e):
    return render_template("base.html", error_403=True), 403


if __name__ == "__main__":
    app.run(debug=False)