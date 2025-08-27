from flask import Flask, request, jsonify
import requests
from bs4 import BeautifulSoup as Soup
from eaxtension import LogE, jsonE

app = Flask(__name__)

@app.route("/data/noti-title/new", methods=["GET"])
def send_noti_new():
    try:
        noti_list = jsonE.load("./data/noti_list.json")
        return jsonify(noti_list), 200
    except FileNotFoundError:
        return jsonify({"Error", "Intetnal error"}), 500

@app.route("/data/noti-title/important", methods=["GET"])
def send_noti_important():
    return

@app.route("/data/noti-title/running-out", methods=["GET"])
def send_noti_running_out():
    return

if __name__ == "__main__":
    app.run(debug=True)