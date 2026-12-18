import asyncio
from pathlib import Path

from backend.app.services.printers.base import PrinterClient, PrinterState
from backend.app.services.printers.klipper import api


class KlipperClient(PrinterClient):
    def __init__(self, ip_address: str) -> None:
        self.ip_address: str = ip_address

    async def get_status(self):
        state: PrinterState = PrinterState()
        try:
            jsonstate = api.get_printer_info(self.ip_address)
            state.connected = True
            state.state = jsonstate["status"]["print_stats"]["state"]
            state.current_print = jsonstate["status"]["print_stats"]["filename"]
            state.gcode_file = state.current_print
            state.layer_num = jsonstate["status"]["print_stats"]["info"]["current_layer"]
            state.total_layers = jsonstate["status"]["print_stats"]["info"]["total_layer"]
            state.progress = jsonstate["status"]["virtual_sdcard"]["progress"]
            # state.remaining_time = jsonstate["status"]

        except api.PrinterConnectionError:
            state.connected = False

        return state

    async def connect(self) -> None:
        return await super().connect()

    async def disconnect(self) -> None:
        return await super().disconnect()

    async def upload_file(self, file_path, remote_path: str | None = None) -> None:
        api.upload_printer_file(self.ip_address, Path(file_path))

    async def start_print(self, remote_file: str) -> None:
        return await super().start_print(remote_file)

    async def stop_print(self) -> None:
        return await super().stop_print()

    async def pause_print(self) -> None:
        return await super().pause_print()

    async def resume_print(self) -> None:
        return await super().resume_print()


if __name__ == "__main__":
    test_printer = KlipperClient("192.168.86.32:7125")
    status = asyncio.run(test_printer.upload_file("/home/jackp/Downloads/printer/BBTEST3DBenchy_PLA_41m0s.gcode"))
    print(status)
