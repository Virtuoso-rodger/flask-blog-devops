import os
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, abort, jsonify

app = Flask(__name__)

# In-memory store (simple for DevOps lab; resets on container restart)
posts = [
    {
        "id": 1,
        "title": "Welcome to Cloud Blog",
        "author": "Team DevOps",
        "body": "Deployed via Docker, Jenkins, and GitHub Actions on Azure.",
        "created_at": "2026-12-31 10:00",
    }
]


@app.route("/")
def index():
    return render_template("index.html", posts=posts, version=os.getenv("APP_VERSION", "v1.0"))


@app.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "Anonymous").strip() or "Anonymous"
        body = request.form.get("body", "").strip()
        if title and body:
            next_id = max((p["id"] for p in posts), default=0) + 1
            posts.append(
                {
                    "id": next_id,
                    "title": title,
                    "author": author,
                    "body": body,
                    "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
                }
            )
            return redirect(url_for("index"))
    return render_template("create.html")


@app.route("/post/<int:post_id>")
def post_detail(post_id):
    post = next((p for p in posts if p["id"] == post_id), None)
    if post is None:
        abort(404)
    return render_template("post.html", post=post)


@app.route("/health")
def health():
    return jsonify({"status": "ok", "version": os.getenv("APP_VERSION", "v1.0")}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))
