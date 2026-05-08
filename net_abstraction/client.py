from netmiko import ConnectHandler
from .handlers.base import BaseDeviceHandler
from .handlers.factory import get_handler

class NetworkClient:
    def __init__(self, ip: str, username: str, password: str, port: int = 22, 
                 manufacturer: str = "cisco", model: str = None, os_version: str = None):
        self.ip = ip
        self.username = username
        self.password = password
        self.port = port
        self.manufacturer = manufacturer.lower()
        self.model = model.lower() if model else None
        self.os_version = os_version.lower() if os_version else None
        
        self.connection = None
        self.handler: BaseDeviceHandler = None

    def connect(self):
        """Establish SSH connection and initialize the appropriate handler."""
        # Base netmiko device type mapping
        device_type_map = {
            "cisco": "cisco_ios",
            "juniper": "juniper_junos",
            "ciena": "ciena_saos"
        }
        
        netmiko_device_type = device_type_map.get(self.manufacturer, "autodetect")
        
        # Refine netmiko device_type based on model if necessary
        if self.manufacturer == "cisco" and self.model and "nexus" in self.model:
            netmiko_device_type = "cisco_nxos"
            
        self.connection = ConnectHandler(
            device_type=netmiko_device_type,
            host=self.ip,
            username=self.username,
            password=self.password,
            port=self.port
        )
        
        self._initialize_handler()

    def _initialize_handler(self):
        """Determine and load the correct handler based on device metadata."""
        self.handler = get_handler(self.connection, self.manufacturer, self.model, self.os_version)

    def disconnect(self):
        """Close the SSH connection."""
        if self.connection:
            self.connection.disconnect()

    # --- Standardized API Methods ---

    def get_bgp_neighbors(self):
        if not self.handler:
            raise RuntimeError("Must connect() before running commands.")
        return self.handler.get_bgp_neighbors()

    def get_interfaces(self):
        if not self.handler:
            raise RuntimeError("Must connect() before running commands.")
        return self.handler.get_interfaces()

    def add_bgp_neighbor(self, peer_ip: str, remote_as: str, local_as: str, **kwargs):
        """Standardized method to configure a new BGP neighbor."""
        if not self.handler:
            raise RuntimeError("Must connect() before running commands.")
        return self.handler.add_bgp_neighbor(peer_ip, remote_as, local_as, **kwargs)

    def get_arp_table(self):
        if not self.handler:
            raise RuntimeError("Must connect() before running commands.")
        return self.handler.get_arp_table()

    def get_system_info(self):
        if not self.handler:
            raise RuntimeError("Must connect() before running commands.")
        return self.handler.get_system_info()
