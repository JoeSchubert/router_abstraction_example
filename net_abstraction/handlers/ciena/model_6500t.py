from typing import List
from ...dtos import BGPNeighborDTO, InterfaceDTO, ArpEntryDTO, SystemInfoDTO
from ..base import BaseDeviceHandler

class Ciena6500THandler(BaseDeviceHandler):
    """Handler for Ciena 6500T"""
    
    def get_bgp_neighbors(self) -> List[BGPNeighborDTO]:
        # The 6500T might use a completely different OS/Command structure (e.g. Waveserver OS or different SAOS)
        if self.os_version == "waveserver":
            output = self.connection.send_command("bgp show peers")
            # TODO: Parse Waveserver OS output
        else:
            output = self.connection.send_command("bgp peer show")
            
        return []

    def get_interfaces(self) -> List[InterfaceDTO]:
        if self.os_version == "waveserver":
            output = self.connection.send_command("port show")
        else:
            output = self.connection.send_command("port show")
        return []

    def add_bgp_neighbor(self, peer_ip: str, remote_as: str, local_as: str, **kwargs) -> bool:
        if self.os_version == "waveserver":
            config_commands = [f"bgp peer create {peer_ip} as {remote_as}"]
        else:
            config_commands = [f"bgp peer create peer {peer_ip} as {remote_as}"]
            
        output = self.connection.send_config_set(config_commands)
        return True

    def get_arp_table(self) -> List[ArpEntryDTO]:
        return []

    def get_system_info(self) -> SystemInfoDTO:
        return SystemInfoDTO(hostname="unknown", model="unknown", os_version="unknown")
