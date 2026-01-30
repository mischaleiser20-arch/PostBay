from flask import Flask, redirect, url_for, render_template, request

app  = Flask(__name__)

posts = []

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        title = request.form.get("title-field")
        username = request.form.get("username-field")
        if title and username:
            posts.insert(0, {"username": username, "title": title})
        return redirect(url_for("home"))
    
    return render_template("index1.html", posts=posts)

if __name__ == "__main__":
    app.run(debug=True)