from flask import Flask

from extensions import db

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = ""

db.init_app(app)


with app.app_context():
    from my_project.auth.route.post_route import bp as post_bp
    from my_project.auth.route.relations_route import bp as relations_bp
    from my_project.auth.route.stories_route import bp as stories_bp
    from my_project.auth.route.user_route import bp as user_bp
    from my_project.auth.route.procedures_route import bp as procedures_bp

    app.register_blueprint(user_bp)
    app.register_blueprint(post_bp)
    app.register_blueprint(stories_bp)
    app.register_blueprint(relations_bp)
    app.register_blueprint(procedures_bp)

if __name__ == "__main__":
    app.run(debug=True)
