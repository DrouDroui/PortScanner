from flask import Flask, request, render_template
import threading, os, webbrowser
from port_scanner import scan
from open_localport import openlocalport
import time

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload():
    start_port = int(request.form["start"])
    end_port = int(request.form["end"])
    ip = request.form["ip"]
    localcheck = request.form.get("localcheck")

    port2open = None
    if localcheck == "on":
        ip = "127.0.0.1"
        port2open = int(request.form["port2open"])
        openlocalport(port2open)
        time.sleep(0.2)  # laisse le port s’ouvrir

    portsouverts = scan(ip, start_port, end_port)

    return render_template(
        "result.html",
        ip=ip,
        start_port=start_port,
        end_port=end_port,
        port2open=port2open,
        portsouverts=portsouverts
    )

def open_browser():
    webbrowser.open("http://127.0.0.1:5000")

if __name__ == "__main__":
    if os.environ.get("WERKZEUG_RUN_MAIN") == "true":
        threading.Timer(1, open_browser).start()

    app.run(debug=True)
