from flask import Flask, request, jsonify
import requests
from bs4 import BeautifulSoup as Soup
from eaxtension import LogE, jsonE

app = Flask(__name__)

@app.route("/data/noti-title", methods=["GET"])
def send_noti_title():
    try:
        url = request.args["url"]
        resp = requests.get(url=url)
        if resp.status_code == 200:      
            soup = Soup(resp.text, "html.parser")
            title_tags = soup.find_all("p", "title")
            if(title_tags != []):
                title_texts = [item.text for item in title_tags]
                return jsonify({"titles": title_texts}), 200
            else:
                return jsonify({"Error": "Cannot found title data from url."})
        else:
            return jsonify({"Error": "URL is not validate."}), 400
    except KeyError:
        return jsonify({"Error": "Cannot found a URL from request."}), 400
    except FileNotFoundError as e:
        LogE.e(e, "Error occured in send_noti_title. (route: /data/noti-title)")
        return 500

if __name__ == "__main__":
    app.run(debug=True)