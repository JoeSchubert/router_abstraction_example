from typing import List
from ...dtos import BGPNeighborDTO, InterfaceDTO, ArpEntryDTO, SystemInfoDTO
from ..base import BaseDeviceHandler

class CiscoGenericHandler(BaseDeviceHandler):
    """Generic fallback handler for Cisco devices"""
    
    def get_bgp_neighbors(self) -> List[BGPNeighborDTO]:
        # Netmiko automatically looks up the ntc-templates index for "show ip bgp summary"
        output = self.connection.send_command("show ip bgp summary", use_textfsm=True)
        
        neighbors = []
        if isinstance(output, list):
            for row in output:
                # Mapping ntc-templates specific keys to our standard DTO
                # These keys match the community ntc-template for "show ip bgp summary"
                neighbors.append(BGPNeighborDTO(
                    peer_ip=row.get("bgp_neigh", ""),
                    remote_as=row.get("neigh_as", ""),
                    state=row.get("state_pfxrcd", ""),
                    uptime=row.get("up_down", "")
                ))
        return neighbors

    def get_interfaces(self) -> List[InterfaceDTO]:
        # Using TextFSM for 'show interfaces'
        output = self.connection.send_command("show interfaces", use_textfsm=True)
        
        interfaces = []
        if isinstance(output, list):
            for row in output:
                interfaces.append(InterfaceDTO(
                    name=row.get("interface", ""),
                    # Mapping status strings to simple 'up'/'down'
                    admin_status="up" if "up" in str(row.get("link_status", "")).lower() else "down",
                    oper_status="up" if "up" in str(row.get("protocol_status", "")).lower() else "down",
                    ip_address=row.get("ip_address") or None,
                    mac_address=row.get("mac_address") or None,
                    description=row.get("description") or None,
                    mtu=int(row.get("mtu")) if str(row.get("mtu", "")).isdigit() else None
                ))
        return interfaces

    def add_bgp_neighbor(self, peer_ip: str, remote_as: str, local_as: str, **kwargs) -> bool:
        """Adds a BGP neighbor via Cisco configuration mode."""
        config_commands = [
            f"router bgp {local_as}",
            f"neighbor {peer_ip} remote-as {remote_as}"
        ]
        
        # Process optional kwargs
        if "description" in kwargs:
            config_commands.append(f"neighbor {peer_ip} description {kwargs['description']}")
            
        # send_config_set automatically enters and exits config mode (conf t)
        output = self.connection.send_config_set(config_commands)
        
        # Simple error checking based on output string
        return "Invalid input" not in output and "Error" not in output

    def get_arp_table(self) -> List[ArpEntryDTO]:
        output = self.connection.send_command("show ip arp", use_textfsm=True)
        arp_table = []
        if isinstance(output, list):
            for row in output:
                arp_table.append(ArpEntryDTO(
                    ip_address=row.get("address", ""),
                    mac_address=row.get("mac", ""),
                    interface=row.get("interface", "")
                ))
        return arp_table

    def get_system_info(self) -> SystemInfoDTO:
        output = self.connection.send_command("show version", use_textfsm=True)
        if isinstance(output, list) and len(output) > 0:
            data = output[0]
            
            # ntc-templates sometimes returns lists for hardware/serial if multiple are found
            model = data.get("hardware", ["unknown"])[0] if isinstance(data.get("hardware"), list) else data.get("hardware", "unknown")
            serial = data.get("serial", ["unknown"])[0] if isinstance(data.get("serial"), list) else data.get("serial")
            
            return SystemInfoDTO(
                hostname=data.get("hostname", "unknown"),
                model=model,
                os_version=data.get("version", "unknown"),
                serial_number=serial,
                uptime=data.get("uptime", "unknown")
            )
        return SystemInfoDTO(hostname="unknown", model="unknown", os_version="unknown")
