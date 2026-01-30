from flask import Flask, redirect, url_for, render_template, request

app  = Flask(__name__)

posts = []

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        text = request.form.get("post")
        if text:
            posts.insert(0, {"user": "Username", "text": text})
        return redirect(url_for("home"))
    
    return render_template("index1.html", posts=posts)

if __name__ == "__main__":
    app.run(debug=True)