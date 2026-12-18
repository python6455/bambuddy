from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass
class PrinterState:
    connected: bool = False
    state: str = "unknown"
    current_print: str | None = None
    subtask_name: str | None = None
    progress: float = 0.0
    remaining_time: int = 0
    layer_num: int = 0
    total_layers: int = 0
    temperatures: dict = field(default_factory=dict)
    raw_data: dict = field(default_factory=dict)
    gcode_file: str | None = None
    subtask_id: str | None = None
    sdcard: bool = False  # SD card inserted


class PrinterClient(ABC):
    @abstractmethod
    async def connect(self) -> None:
        pass

    @abstractmethod
    async def disconnect(self) -> None:
        pass

    @abstractmethod
    async def get_status(self) -> "PrinterState":
        pass

    @abstractmethod
    async def start_print(
        self,
        remote_file: str,
    ) -> None:
        pass

    @abstractmethod
    async def stop_print(self) -> None:
        pass

    @abstractmethod
    async def pause_print(self) -> None:
        pass

    @abstractmethod
    async def resume_print(self) -> None:
        pass

    @abstractmethod
    async def upload_file(
        self,
        file_path,  # Path:
        remote_path: str | None = None,
    ) -> None:
        pass
