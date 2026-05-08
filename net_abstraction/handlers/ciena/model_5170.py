from typing import List
from ...dtos import BGPNeighborDTO, InterfaceDTO, ArpEntryDTO, SystemInfoDTO
from ..base import BaseDeviceHandler

class Ciena5170Handler(BaseDeviceHandler):
    """Handler for Ciena 5170"""
    
    def get_bgp_neighbors(self) -> List[BGPNeighborDTO]:
        if self.os_version and self.os_version.startswith("10."):
            output = self.connection.send_command("show bgp peers")
            # TODO: Parse for SAOS 10.x
        else:
            output = self.connection.send_command("bgp peer show")
            
        return []

    def get_interfaces(self) -> List[InterfaceDTO]:
        if self.os_version and self.os_version.startswith("10."):
            output = self.connection.send_command("show interfaces")
        else:
            output = self.connection.send_command("port show")
        return []

    def add_bgp_neighbor(self, peer_ip: str, remote_as: str, local_as: str, **kwargs) -> bool:
        if self.os_version and self.os_version.startswith("10."):
            config_commands = [
                f"router bgp {local_as}",
                f"neighbor {peer_ip} remote-as {remote_as}"
            ]
        else:
            config_commands = [f"bgp peer create peer {peer_ip} as {remote_as}"]
            
        output = self.connection.send_config_set(config_commands)
        return True

    def get_arp_table(self) -> List[ArpEntryDTO]:
        return []

    def get_system_info(self) -> SystemInfoDTO:
        return SystemInfoDTO(hostname="unknown", model="unknown", os_version="unknown")
