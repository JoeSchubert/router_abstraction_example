# Expose primary classes at the package level
from .client import NetworkClient
from .dtos import BGPNeighborDTO

__all__ = ["NetworkClient", "BGPNeighborDTO"]
