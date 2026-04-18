from flask import request, Response
from shared_utils import files as shared_files


def read_file():
    name = request.args.get("name", "")
    try:
        data = shared_files.read_user_file(name)
    except OSError as exc:
        return Response(str(exc), status=500)
    return Response(data, mimetype="text/plain")


def fetch_remote():
    url = request.args.get("url", "")
    return Response(shared_files.fetch_remote(url), mimetype="text/plain")
