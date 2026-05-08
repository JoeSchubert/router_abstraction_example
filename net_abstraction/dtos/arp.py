from dataclasses import dataclass

@dataclass
class ArpEntryDTO:
    ip_address: str
    mac_address: str
    interface: str
    state: str = "reachable"
