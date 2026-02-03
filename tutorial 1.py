from flask import Flask, redirect, url_for, render_template, request

app  = Flask(__name__)

posts = []

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        title = request.form.get("title-field")
        username = request.form.get("username-field")
        if title and username:
            posts.insert(0, {
                "id": len(posts),
                "username": username,
                "title": title,
                "likes": 0,
                "dislikes": 0
                })
        return redirect(url_for("home"))
    
    return render_template("index1.html", posts=posts)

@app.route("/post/<int:post_id>/like", methods=["POST"])
def like_post(post_id):
    for post in posts:
        if post["id"] == post_id:
            post["likes"] += 1
            break
    return redirect(url_for("home"))

@app.route("/post/<int:post_id>/dislike", methods=["POST"])
def dislike_post(post_id):
    for post in posts:
        if post["id"] == post_id:
            post["dislikes"] += 1
            break
    return redirect(url_for("home"))    


if __name__ == "__main__":
    app.run(debug=True)