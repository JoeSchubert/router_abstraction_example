from typing import List
from ...dtos import BGPNeighborDTO, InterfaceDTO, ArpEntryDTO, SystemInfoDTO
from ..base import BaseDeviceHandler

class CienaGenericHandler(BaseDeviceHandler):
    """Generic fallback handler for Ciena devices"""
    
    def get_bgp_neighbors(self) -> List[BGPNeighborDTO]:
        # Using TextFSM for parsing via Netmiko's built-in use_textfsm flag
        # This requires the ntc-templates package and NET_TEXTFSM environment variable to be set
        output = self.connection.send_command("bgp peer show", use_textfsm=True)
        
        neighbors = []
        
        # When use_textfsm=True, netmiko returns a list of dictionaries if parsing succeeds
        if isinstance(output, list):
            for row in output:
                # TextFSM returns a list of dicts. We map the dict keys to our DTO.
                # Assuming a custom TextFSM template returns these keys for Ciena
                neighbors.append(BGPNeighborDTO(
                    peer_ip=row.get("peer_ip", ""),
                    remote_as=row.get("remote_as", ""),
                    state=row.get("state", ""),
                    uptime=row.get("uptime", "")
                ))
        return neighbors

    def get_interfaces(self) -> List[InterfaceDTO]:
        output = self.connection.send_command("port show", use_textfsm=True)
        interfaces = []
        if isinstance(output, list):
            for row in output:
                interfaces.append(InterfaceDTO(
                    name=row.get("port", ""),
                    admin_status=row.get("admin_state", "").lower(),
                    oper_status=row.get("oper_state", "").lower(),
                    description=row.get("description") or None,
                    mtu=int(row.get("mtu")) if str(row.get("mtu", "")).isdigit() else None
                ))
        return interfaces

    def add_bgp_neighbor(self, peer_ip: str, remote_as: str, local_as: str, **kwargs) -> bool:
        # Example Ciena SAOS configuration for BGP
        config_commands = [
            f"bgp peer create peer {peer_ip} as {remote_as}"
        ]
        
        if "description" in kwargs:
            config_commands.append(f"bgp peer set peer {peer_ip} description {kwargs['description']}")
            
        output = self.connection.send_config_set(config_commands)
        return "ERROR" not in output and "invalid" not in output.lower()

    def get_arp_table(self) -> List[ArpEntryDTO]:
        output = self.connection.send_command("arp show", use_textfsm=True)
        arp_table = []
        if isinstance(output, list):
            for row in output:
                arp_table.append(ArpEntryDTO(
                    ip_address=row.get("ip_address", ""),
                    mac_address=row.get("mac_address", ""),
                    interface=row.get("interface", "")
                ))
        return arp_table

    def get_system_info(self) -> SystemInfoDTO:
        output = self.connection.send_command("system show", use_textfsm=True)
        if isinstance(output, list) and len(output) > 0:
            data = output[0]
            return SystemInfoDTO(
                hostname=data.get("hostname", "unknown"),
                model=data.get("model", "unknown"),
                os_version=data.get("version", "unknown"),
                serial_number=data.get("serial", "unknown"),
                uptime=data.get("uptime", "unknown")
            )
        return SystemInfoDTO(hostname="unknown", model="unknown", os_version="unknown")
