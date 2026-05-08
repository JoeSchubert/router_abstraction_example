from abc import ABC, abstractmethod
from typing import List
from ..dtos import BGPNeighborDTO, InterfaceDTO, ArpEntryDTO, SystemInfoDTO

class BaseDeviceHandler(ABC):
    """
    Abstract base class for all device handlers.
    Enforces that all device-specific handlers implement the standard API.
    """
    def __init__(self, connection, model: str = None, os_version: str = None):
        self.connection = connection
        self.model = model
        self.os_version = os_version

    @abstractmethod
    def get_bgp_neighbors(self) -> List[BGPNeighborDTO]:
        """Fetch and parse BGP neighbors from the device."""
        pass

    @abstractmethod
    def get_interfaces(self) -> List[InterfaceDTO]:
        """Fetch and parse interfaces from the device."""
        pass

    @abstractmethod
    def add_bgp_neighbor(self, peer_ip: str, remote_as: str, local_as: str, **kwargs) -> bool:
        """Configure a new BGP neighbor on the device."""
        pass

    @abstractmethod
    def get_arp_table(self) -> List[ArpEntryDTO]:
        """Fetch and parse the ARP table from the device."""
        pass

    @abstractmethod
    def get_system_info(self) -> SystemInfoDTO:
        """Fetch system-level information from the device."""
        pass

    # Add other abstract methods here as the library grows, e.g.:
    # @abstractmethod
    # def get_interfaces(self) -> List[InterfaceDTO]: pass
