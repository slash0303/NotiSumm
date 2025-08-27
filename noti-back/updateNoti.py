import time as t
import requests
from bs4 import BeautifulSoup as Soup
from eaxtension import LogE, jsonE

NOTI_LIST_DIR = "./data/noti_list.json"

if __name__ == "__main__":
    prev_noti_list = jsonE.load(NOTI_LIST_DIR)
    while True:
        resp = requests.get("https://www.kookmin.ac.kr/user/kmuNews/notice/index.do")
        if resp.status_code == 200:      
            soup = Soup(resp.text, "html.parser")
            title_tags = soup.find_all("p", "title")
            if(title_tags != []):
                title_texts = [item.text for item in title_tags]
            else:
                LogE.E("Error occured in update", "Cannot found title data from url.")
                continue
        else:
            LogE.E("Error occured in update", "URL is not validate.")
            continue

        prev_noti_titles = prev_noti_list["titles"]
        if prev_noti_titles != title_texts:
            LogE.g("List changed", f"prev:\n{prev_noti_titles}\n\ncurrent:\n{title_texts}")
            jsonE.dumps(NOTI_LIST_DIR, {"titles": title_texts})

        t.sleep(300)

        """
        try:
            resp = requests.get(url="https://www.kookmin.ac.kr/user/kmuNews/notice/index.do")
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
        """