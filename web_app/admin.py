from flask import request, jsonify, Response
from shared_utils import database, files


def raw_query():
    sql = request.args.get("sql", "")
    rows = database.raw_query(sql)
    return jsonify(list(rows or []))


def backup_database():
    target = request.args.get("target", "/tmp/backup.sql")
    out = files.exec_command("mysqldump app > " + target)
    return Response(out or "done", mimetype="text/plain")
