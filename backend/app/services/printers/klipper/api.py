from pathlib import Path

import requests
from httpx import ConnectError


class PrinterConnectionError(Exception):
    """Unable to communicate with the printer."""


def get_printer_data(endpoint: str):
    try:
        response = requests.get(url=f"http://{endpoint}", timeout=3)
        response.raise_for_status()
        data = response.json()["result"]
        return data
    except ConnectError:
        raise PrinterConnectionError("Printer request failed")
    except TimeoutError:
        raise PrinterConnectionError("Printer IP Timed Out")


def post_printer_data(endpoint: str, payload, files=None):
    try:
        response = requests.post(url=f"http://{endpoint}", json=payload)
        response.raise_for_status()
        return response.json()
    except ConnectError:
        raise PrinterConnectionError("Printer request failed on POST")
    except TimeoutError:
        raise PrinterConnectionError("Printer address timed out")


def send_printer_gcode(url, gcode):
    post_printer_data(f"{url}/printer/gcode/script", {"script": gcode})


def upload_printer_file(url, file: Path):
    with file.open() as f:
        post_printer_data(f"{url}/server/files/upload", payload={"print": "false"}, files={"file": f})


def get_printer_info(url: str):
    """Return printer info from /printer/objects/query?print_stats&virtual_sdcard&display_status"""
    print(url + "/printer/info")
    return get_printer_data(
        endpoint=url + "/printer/objects/query?print_stats&virtual_sdcard&display_status"
    )  # "/printer/info")


def stop_print(url: str):
    pass


if __name__ == "__main__":
    # print(post_printer_data(
    #     "192.168.86.32:7125/printer/gcode/script",
    #     {"script":"G28"}))
    # print(get_printer_info(url="192.168.86.32:7125"))#["status"]["print_stats"]["state"])
    send_printer_gcode("192.168.86.32:7125", "G28")
