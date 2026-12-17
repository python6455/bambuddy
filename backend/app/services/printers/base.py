from abc import ABC, abstractmethod


class PrinterClient(ABC):
    @abstractmethod
    async def connect() -> None:
        pass

    @abstractmethod
    async def disconnect() -> None:
        pass

    @abstractmethod
    async def get_status() -> None:
        pass
