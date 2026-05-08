from typing import Optional
from ..base import BaseDeviceHandler
from .nexus import CiscoNexusHandler
from .ios import CiscoIOSHandler
from .generic import CiscoGenericHandler

def get_cisco_handler(connection, model: Optional[str], os_version: Optional[str]) -> BaseDeviceHandler:
    model = model.lower() if model else ""
    os_version = os_version.lower() if os_version else ""
    
    if "nexus" in model or "nxos" in os_version:
        return CiscoNexusHandler(connection, model, os_version)
    elif "ios" in model or "asr" in model or "isr" in model:
        return CiscoIOSHandler(connection, model, os_version)
    else:
        # Defaulting to the generic Cisco handler
        return CiscoGenericHandler(connection, model, os_version)
