from flask import Flask
from config.mysqlconnection import connectToMySQL
from controllers.usuario_controller import usuario_bp
from models.usuario import crear_tabla

app = Flask(__name__)
app.config.from_object(connectToMySQL)
app.register_blueprint(usuario_bp)

if __name__ == "__main__":
    crear_tabla()
    app.run(debug=True)
