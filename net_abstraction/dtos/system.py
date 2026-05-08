from dataclasses import dataclass
from typing import Optional

@dataclass
class SystemInfoDTO:
    hostname: str
    model: str
    os_version: str
    serial_number: Optional[str] = None
    uptime: Optional[str] = None
