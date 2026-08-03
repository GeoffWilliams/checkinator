from flask import Flask, jsonify, send_file, request, abort
from werkzeug.serving import make_server
from settings import (
    get_config
)
import logging
import os

from version import version

from constants import (
    APP_NAME,
)

import threading

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILES_DIR = os.path.join(BASE_DIR, "..", "res")

logger = logging.getLogger(__name__)
app = Flask(__name__)
server = None

api_shutdown_event = threading.Event()



#
# API - Info
#
@app.route("/")
def root():
    return send_file(
        os.path.join(FILES_DIR, "index.html"), 
        mimetype="text/html"
    )

@app.route("/outage_viewer")
def outage_viewer():
    """
    Main page
    """
    return send_file(
        os.path.join(FILES_DIR, "outage_viewer.html"), 
        mimetype="text/html"
    )

@app.route("/info")
def info():
    """
    Test if the server is alive and return the current version
    """
    return jsonify({APP_NAME: version})

@app.route("/csv")
def csv():
    """
    Return the current CSV file we are configured to write to
    """
    if get_config().ping.csv_file:
        return send_file(
            get_config().ping.csv_file,
            mimetype="text/csv",
        )
    else:        
        abort(404, description="CSV output file not configured")




def start_api():
    global server
    if not get_config().http.enabled:
        logger.info("HTTP API disabled in config file")
        return
    
    logger.info("start HTTP api...")
    server = make_server(
        get_config().http.host, 
        get_config().http.port, 
        app
    )

    server.serve_forever()

def stop_api():
    if not get_config().http.enabled:
        return
    server.shutdown() 
