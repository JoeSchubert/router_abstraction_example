from typing import List
from ...dtos import BGPNeighborDTO, InterfaceDTO, ArpEntryDTO, SystemInfoDTO
from ..base import BaseDeviceHandler

class CiscoIOSHandler(BaseDeviceHandler):
    """Handler for Cisco IOS and IOS-XE devices"""
    
    def get_bgp_neighbors(self) -> List[BGPNeighborDTO]:
        # Branch on OS version if needed (e.g. IOS vs IOS-XE differences)
        if self.os_version and "xe" in self.os_version:
            output = self.connection.send_command("show ip bgp summary")
        else:
            output = self.connection.send_command("show ip bgp summary")
            
        # TODO: Implement TextFSM or Regex parsing for IOS output
        return []

    def get_interfaces(self) -> List[InterfaceDTO]:
        output = self.connection.send_command("show ip interface brief")
        # TODO: Implement parsing logic for IOS
        return []

    def add_bgp_neighbor(self, peer_ip: str, remote_as: str, local_as: str, **kwargs) -> bool:
        config_commands = [
            f"router bgp {local_as}",
            f"neighbor {peer_ip} remote-as {remote_as}"
        ]
        output = self.connection.send_config_set(config_commands)
        return "Invalid input" not in output

    def get_arp_table(self) -> List[ArpEntryDTO]:
        return []

    def get_system_info(self) -> SystemInfoDTO:
        return SystemInfoDTO(hostname="unknown", model="unknown", os_version="unknown")
