from flask import Flask

def create_app():
    app = Flask(__name__)

    @app.route('/')
    def home():
        return "Hello Tanisha! This is my CI/CD project."

    return app
