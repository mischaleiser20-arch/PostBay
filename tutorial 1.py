from flask import Flask, redirect, url_for, render_template, request
from flask_sqlalchemy import SQLAlchemy

app  = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:@localhost/postbaydb"

db = SQLAlchemy(app)

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)
    title = db.Column(db.String(200), nullable=False)
    likes = db.Column(db.Integer, default=0)
    dislikes = db.Column(db.Integer, default=0)
    
with app.app_context():
    db.create_all()


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        title = request.form.get("title-field")
        username = request.form.get("username-field")
        if title and username:
            new_post = Post(username=username, title=title)
            db.session.add(new_post)
            db.session.commit()
        return redirect(url_for("home"))
    
    posts = Post.query.order_by(Post.id.desc()).all()
    return render_template("index1.html", posts=posts)

@app.route("/post/<int:post_id>/like", methods=["POST"])
def like_post(post_id):
    post = Post.query.get(post_id)
    if post:
        post.likes += 1
        db.session.commit()
    return redirect(url_for("home"))

@app.route("/post/<int:post_id>/dislike", methods=["POST"])
def dislike_post(post_id):
    post = Post.query.get(post_id)
    if post:
        post.dislikes += 1
        db.session.commit()
    return redirect(url_for("home"))   

@app.route("/post/<int:post_id>/delete", methods=["POST"])
def delete_post(post_id):
    post = Post.query.get_or_404(post_id)
    db.session.delete(post)
    db.session.commit()
    return redirect(url_for('home')) 


if __name__ == "__main__":
    app.run(debug=True)