from dataclasses import dataclass
from typing import Optional

@dataclass
class InterfaceDTO:
    name: str
    admin_status: str  # e.g., "up" or "down"
    oper_status: str   # e.g., "up" or "down"
    ip_address: Optional[str] = None
    mac_address: Optional[str] = None
    description: Optional[str] = None
    mtu: Optional[int] = None
