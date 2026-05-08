from typing import Optional
from .base import BaseDeviceHandler

def get_handler(connection, manufacturer: str, model: Optional[str], os_version: Optional[str]) -> BaseDeviceHandler:
    """
    Dynamically routes to the correct vendor factory to get the device-specific handler.
    """
    manufacturer = manufacturer.lower() if manufacturer else "unknown"
    
    if manufacturer == "ciena":
        from .ciena.factory import get_ciena_handler
        return get_ciena_handler(connection, model, os_version)
    elif manufacturer == "cisco":
        from .cisco.factory import get_cisco_handler
        return get_cisco_handler(connection, model, os_version)
    else:
        raise ValueError(f"Unsupported manufacturer: {manufacturer}")
