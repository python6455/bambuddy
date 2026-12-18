from backend.app.services.printers.base import PrinterClient


class KlipperCLient(PrinterClient):
    def __init__(self) -> None:
        pass

    async def upload_file(self, file_path, remote_path: str | None = None) -> str:
        return await super().upload_file(file_path, remote_path)

    async def start_print(self, remote_file: str) -> None:
        return await super().start_print(remote_file)
