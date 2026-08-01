import requests
import html
from config import Config


def get_static_tables(page=1, keyword=""):

    url = (
        "https://webapi.bps.go.id/v1/api/list/"
        "model/statictable/"
        f"domain/{Config.BPS_DOMAIN}/"
        "lang/ind/"
        f"page/{page}/"
    )

    if keyword:

        url += f"keyword/{keyword}/"

    url += f"key/{Config.BPS_API_KEY}/"

    try:
        print(url)
        response = requests.get(url)

        data = response.json()

        if data["status"] == "OK":

            return {
                "info": data["data"][0],
                "tables": data["data"][1]
            }

        return {
            "info": {},
            "tables": []
        }

    except Exception as e:

        print(e)

        return {
            "info": {},
            "tables": []
        }

def get_table_detail(table_id):

    url = (
        "https://webapi.bps.go.id/v1/api/view/"
        f"domain/{Config.BPS_DOMAIN}/"
        "model/statictable/"
        "lang/ind/"
        f"id/{table_id}/"
        f"key/{Config.BPS_API_KEY}/"
    )

    try:
        print(url)
        response = requests.get(url)
        data = response.json()

        if data["status"] == "OK":

            data["data"]["table"] = html.unescape(
                data["data"]["table"]
            )

        return data

    except Exception as e:

        print(e)
        return None