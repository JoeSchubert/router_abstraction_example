from typing import Optional
from ..base import BaseDeviceHandler
from .model_3926 import Ciena3926Handler
from .model_5170 import Ciena5170Handler
from .model_6500t import Ciena6500THandler
from .generic import CienaGenericHandler

def get_ciena_handler(connection, model: Optional[str], os_version: Optional[str]) -> BaseDeviceHandler:
    model = model.lower() if model else ""
    
    if model == "3926":
        return Ciena3926Handler(connection, model, os_version)
    elif model == "5170":
        return Ciena5170Handler(connection, model, os_version)
    elif model == "6500t":
        return Ciena6500THandler(connection, model, os_version)
    else:
        # Fallback to generic Ciena handler if model is not specifically defined
        return CienaGenericHandler(connection, model, os_version)
