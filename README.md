# NetAbstraction Library

A highly granular, modular Python library built on top of `netmiko` to provide a standardized API for interacting with network devices across different manufacturers, models, and OS versions.

## Features

- **Standardized DTOs**: Regardless of the underlying hardware (e.g., Cisco IOS, Cisco Nexus, Ciena SAOS 8/10), the data returned is always mapped to consistent Python Data Classes (DTOs).
- **Deep Granularity**: Uses a Factory Pattern to intelligently route commands to the correct vendor, model, and OS-specific handler.
- **Generic Fallbacks**: If a specific model handler isn't defined, it gracefully falls back to a generic vendor handler.
- **TextFSM Integration**: Natively utilizes `ntc-templates` to parse complex CLI outputs into structured dictionaries before mapping to DTOs.
- **Read & Write**: Supports both retrieving device state (`get_bgp_neighbors`, `get_interfaces`) and configuring devices (`add_bgp_neighbor`).

## Installation Requirements

```bash
pip install netmiko ntc-templates
```

*Note: Ensure your `NET_TEXTFSM` environment variable is pointing to your `ntc-templates` directory if you are using the generic parsers to automatically map outputs.*

## Usage

### 1. Initialization and Connection

Create a `NetworkClient` by supplying connection details and device metadata. The metadata (`manufacturer`, `model`, `os_version`) is crucial as it determines which specific handler factory will be loaded.

```python
from net_abstraction import NetworkClient

# Initialize the client for a specific device
client = NetworkClient(
    ip="192.168.1.10",
    username="admin",
    password="password123",
    manufacturer="ciena",  # e.g., 'cisco', 'ciena', 'juniper'
    model="3926",          # e.g., 'nexus', '3926', '6500t'
    os_version="10.7"      # e.g., '10.7', 'saos8'
)

# Establish the SSH connection and load the appropriate handler
client.connect()
```

### 2. Retrieving Data (Standardized DTOs)

Call standard methods to retrieve data. The output will be a list of Data Transfer Objects (DTOs), so you can rely on standard properties in your downstream applications instead of constantly parsing raw text.

```python
# Get System Info
system = client.get_system_info()
print(f"Connected to {system.hostname} running {system.os_version}")

# Get ARP Table
arp_entries = client.get_arp_table()
for arp in arp_entries:
    print(f"IP: {arp.ip_address} -> MAC: {arp.mac_address} on {arp.interface}")

# Get Interfaces
interfaces = client.get_interfaces()
for intf in interfaces:
    print(f"Interface: {intf.name} | Status: {intf.admin_status}/{intf.oper_status} | IP: {intf.ip_address}")

# Get BGP Neighbors
neighbors = client.get_bgp_neighbors()
for neighbor in neighbors:
    print(f"Peer: {neighbor.peer_ip} | AS: {neighbor.remote_as} | State: {neighbor.state}")
```

### 3. Configuring the Device

You can also push configurations. The library utilizes `netmiko`'s `send_config_set()` under the hood to automatically handle entering configuration mode, applying the commands using the correct vendor/OS syntax, and safely exiting.

```python
# Add a new BGP neighbor
success = client.add_bgp_neighbor(
    peer_ip="10.0.0.5",
    remote_as="65000",
    local_as="64512",
    description="Connection to ISP-A"
)

if success:
    print("BGP neighbor configured successfully!")
```

### 4. Disconnect

Always ensure you disconnect gracefully to prevent leaving open SSH sessions (VTY lines) on the device.

```python
client.disconnect()
```

## Architecture & Extending the Library

The library uses a highly modular **Strategy/Factory Pattern** allowing it to scale massively without individual files becoming bloated.

```text
net_abstraction/
├── dtos/                # Contains all Data Classes (e.g., bgp.py, interfaces.py)
├── client.py            # Main public API wrapper
└── handlers/
    ├── base.py          # Abstract base class enforcing the standard method signatures
    ├── factory.py       # Main factory delegating to vendor factories
    ├── ciena/
    │   ├── factory.py   # Returns specific model handler or generic fallback
    │   ├── generic.py   # Generic Ciena fallback handler
    │   └── model_3926.py# Specific Ciena 3926 handler (with internal OS branching)
    └── cisco/
        ├── factory.py
        ├── generic.py
        ├── ios.py
        └── nexus.py
```

### How to Add a New Command (e.g., `get_routing_table`)
1. **Create/Update DTO**: Define `RouteDTO` in `net_abstraction/dtos/routing.py` and export it in `dtos/__init__.py`.
2. **Update Base Handler**: Add the `@abstractmethod def get_routing_table(self)` signature to `BaseDeviceHandler` in `handlers/base.py`.
3. **Implement Generic Fallbacks**: Implement the logic in the generic handlers (e.g., `handlers/cisco/generic.py`) using standard commands and `use_textfsm=True`.
4. **Implement Specific Overrides**: If a specific model or OS requires a unique command (e.g., `show ip route` vs `show route`), implement/override the method in the specific model's file (e.g., `model_3926.py`).
5. **Update Client**: Expose `def get_routing_table(self):` on the `NetworkClient` in `client.py` to route the request to the active handler.
