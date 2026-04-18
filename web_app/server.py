from flask import Flask
from . import users, admin, files

app = Flask(__name__)

app.add_url_rule("/login", view_func=users.do_login)
app.add_url_rule("/profile", view_func=users.show_profile)
app.add_url_rule("/search", view_func=users.search_users)
app.add_url_rule("/admin/query", view_func=admin.raw_query)
app.add_url_rule("/admin/backup", view_func=admin.backup_database)
app.add_url_rule("/files/read", view_func=files.read_file)
app.add_url_rule("/files/fetch", view_func=files.fetch_remote)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
