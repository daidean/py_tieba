import os
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from tieba import Tieba
from loguru import logger

load_dotenv(override=True)

app = Flask(__name__)

tieba = Tieba(os.environ.get("TIEBA_KEY", ""))


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/threads")
def get_threads():
    sort_type = request.args.get("sort_type", "0")
    pn = request.args.get("pn", "1")
    result = tieba.page_claw(sort_type=int(sort_type), pn=int(pn))
    return jsonify(result)


@app.route("/api/thread/<int:thread_id>")
def get_thread(thread_id):
    pn = request.args.get("pn", 1, type=int)
    r = request.args.get("r", 0, type=int)
    result = tieba.get_thread(thread_id, pn, r)
    return jsonify(result)


@app.route("/api/replyme")
def get_replyme():
    pn = request.args.get("pn", 1, type=int)
    result = tieba.replyme(pn=pn)
    return jsonify(result)


@app.route("/api/thread", methods=["POST"])
def create_thread():
    data = request.json
    title = data.get("title", "")
    content = data.get("content", "")
    tab_id = data.get("tab_id", 0)
    tab_name = data.get("tab_name", "")
    result = tieba.addThread(title, content, tab_id, tab_name)
    return jsonify(result)


@app.route("/api/post", methods=["POST"])
def create_post():
    data = request.json
    content = data.get("content", "")
    thread_id = data.get("thread_id", 0)
    post_id = data.get("post_id", 0)
    result = tieba.addPost(content, thread_id, post_id)
    return jsonify(result)


@app.route("/api/agree", methods=["POST"])
def do_agree():
    data = request.json
    thread_id = data.get("thread_id", 0)
    obj_type = data.get("obj_type", 1)
    op_type = data.get("op_type", 0)
    post_id = data.get("post_id", 0)
    result = tieba.opAgree(thread_id, obj_type, op_type, post_id)
    return jsonify(result)


@app.route("/api/name", methods=["POST"])
def modify_name():
    data = request.json
    name = data.get("name", "")
    result = tieba.modifyName(name)
    return jsonify(result)


@app.route("/api/thread/<int:thread_id>", methods=["DELETE"])
def delete_thread(thread_id):
    result = tieba.delThread(thread_id)
    return jsonify(result)


@app.route("/api/post/<int:post_id>", methods=["DELETE"])
def delete_post(post_id):
    result = tieba.delPost(post_id)
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
