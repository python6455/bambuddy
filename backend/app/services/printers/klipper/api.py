import requests


def _get_printer_info(url: str):
    response = requests.get(f"http://{url}/printer/info")
    response.raise_for_status()
    data = response.json()["result"]
    return data


if __name__ == "__main__":
    print(_get_printer_info(url="192.168.86.32:4409"))
