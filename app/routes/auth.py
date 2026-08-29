from flask import Blueprint, render_template, redirect, url_for, flash, request

from flask_login import login_user, logout_user, login_required

from ..extensions import db
from ..models import Usuario

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email")
        senha = request.form.get("senha")

        usuario = db.session.execute(
            db.select(Usuario).where(Usuario.email == email)
        ).scalar_one_or_none()

        if usuario and usuario.verificar_senha(senha):

            login_user(usuario)

            return redirect(url_for("main.index"))

        flash("Email ou senha inválidos.", "danger")

    return render_template("auth/login.html")


@auth_bp.route("/logout")
@login_required
def logout():

    logout_user()

    return redirect(url_for("main.index"))
