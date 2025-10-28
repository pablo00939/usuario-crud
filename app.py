from flask import Flask
from config import Config
from controllers.usuario_controller import usuario_bp
from models.usuario import crear_tabla

app = Flask(__name__)
app.config.from_object(Config)
app.register_blueprint(usuario_bp)

if __name__ == "__main__":
    crear_tabla()
    app.run(debug=True)
