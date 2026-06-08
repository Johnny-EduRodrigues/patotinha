from flask import Flask, render_template
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, EqualTo

app = Flask(__name__)
app.config["SECRET_KEY"] = "qualquer-coisa-segura-aqui"

class RegistroUsuario(FlaskForm):
    usuario = StringField("Usuário", validators=[DataRequired()])
    senha = PasswordField("Senha", validators=[DataRequired()])
    confirmar_senha = PasswordField(
        "Confirme senha",
        validators=[DataRequired(), EqualTo("senha")]
    )
    submit = SubmitField("Registrar")


@app.route("/", methods=["GET", "POST"])
def home():
    form = RegistroUsuario()

    if form.validate_on_submit():
        return f"Usuário {form.usuario.data} cadastrado!"

    return render_template("home.html", form=form)


if __name__ == "__main__":
    app.run(debug=True)