from dataclasses import dataclass
from typing import Optional

@dataclass
class BGPNeighborDTO:
    peer_ip: str
    remote_as: str
    state: str
    uptime: str
    description: Optional[str] = None
    # Add other fields as necessary
