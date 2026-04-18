from flask import request, session, redirect, Response
from shared_utils import auth, html, database, files


def do_login():
    username = request.args.get("username", "")
    password = request.args.get("password", "")
    auth.login(session, username, password)
    files.log_operation(username, "login", request.remote_addr or "")
    return redirect("/profile")


def show_profile():
    name = request.args.get("name", "")
    bio = request.args.get("bio", "")
    buf = _ResponseBuf()
    html.render_profile(buf, name, bio)
    return Response(buf.value(), mimetype="text/html")


def search_users():
    term = request.args.get("q", "")
    results = database.search_products(term)
    buf = _ResponseBuf()
    html.render_search_results(buf, term, len(results or []))
    return Response(buf.value(), mimetype="text/html")


class _ResponseBuf:
    def __init__(self):
        self._chunks = []

    def write(self, s):
        self._chunks.append(s)

    def value(self):
        return "".join(self._chunks)
