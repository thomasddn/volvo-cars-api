"""Volvo Cars API scopes."""

from collections.abc import Iterable
from enum import StrEnum


class VolvoApi(StrEnum):
    """Volvo Cars APIs, used to select which scopes to request."""

    CONNECTED_VEHICLE = "connected_vehicle"
    ENERGY = "energy"
    LOCATION = "location"
    ENERGY_DEVICE = "energy_device"


VEHICLE_APIS: tuple[VolvoApi] = (
    VolvoApi.CONNECTED_VEHICLE,
    VolvoApi.ENERGY,
    VolvoApi.LOCATION,
)
WALLBOX_APIS: tuple[VolvoApi] = VolvoApi.ENERGY_DEVICE


class RestrictedScope(StrEnum):
    """Privacy and security related scopes."""

    LOCK = "conve:lock"
    UNLOCK = "conve:unlock"
    ENGINE_START_STOP = "conve:engine_start_stop"
    HONK_FLASH = "conve:honk_flash"
    LOCATION = "location:read"
    WALLBOX_WRITE = "energy_device:wallbox:write"
    WALLBOX_CONTROL = "energy_device:wallbox:control"


# Scopes per type for the new Volvo ID system
OPENID_SCOPES = ["openid"]

# Connected Vehicle API scopes, excluding restricted scopes
CONVE_SCOPES = [
    "conve:battery_charge_level",
    "conve:brake_status",
    "conve:climatization_start_stop",
    "conve:command_accessibility",
    "conve:commands",
    "conve:connectivity_status",
    "conve:diagnostics_engine_status",
    "conve:diagnostics_workshop",
    "conve:doors_status",
    "conve:engine_status",
    "conve:environment",
    "conve:fuel_status",
    "conve:lock_status",
    "conve:navigation",
    "conve:odometer_status",
    "conve:trip_statistics",
    "conve:tyre_status",
    "conve:vehicle_relation",
    "conve:warnings",
    "conve:windows_status",
]

# Energy API scopes
ENERGY_SCOPES = [
    "energy:capability:read",
    "energy:state:read",
]

# Energy device scopes, excluding restricted scopes
ENERGY_DEVICE_SCOPES = [
    "energy_device:user_id_token:readwrite",
    "energy_device:wallbox:read",
]

# Scopes and restricted scopes per API
_API_SCOPES: dict[VolvoApi, tuple[list[str], list[str]]] = {
    VolvoApi.CONNECTED_VEHICLE: (
        CONVE_SCOPES,
        [
            RestrictedScope.LOCK.value,
            RestrictedScope.UNLOCK.value,
            RestrictedScope.ENGINE_START_STOP.value,
            RestrictedScope.HONK_FLASH.value,
        ],
    ),
    VolvoApi.ENERGY: (ENERGY_SCOPES, []),
    VolvoApi.LOCATION: ([], [RestrictedScope.LOCATION.value]),
    VolvoApi.ENERGY_DEVICE: (
        ENERGY_DEVICE_SCOPES,
        [
            RestrictedScope.WALLBOX_WRITE.value,
            RestrictedScope.WALLBOX_CONTROL.value,
        ],
    ),
}


def get_scopes(
    apis: Iterable[VolvoApi] = VolvoApi, *, restricted: bool = False
) -> list[str]:
    """Return the scopes of the given APIs on the new Volvo ID system.

    Legacy clients (client IDs starting with `dc-`) must keep using
    `DEFAULT_SCOPES` or `ALL_SCOPES` until the migration deadline.
    """
    selected = set(apis)
    api_scopes = [s for api, s in _API_SCOPES.items() if api in selected]

    scopes = [*OPENID_SCOPES]
    scopes.extend(scope for regular, _ in api_scopes for scope in regular)

    if restricted:
        scopes.extend(scope for _, restr in api_scopes for scope in restr)

    return scopes


# Deprecated: use `get_scopes()` instead. These keep the legacy Volvo ID scopes
# (client IDs starting with `dc-`) until the migration deadline has passed, so
# existing applications don't request scopes they were never registered with.
# After that, they'll contain the scopes of `VEHICLE_APIS` on the new server.
DEFAULT_SCOPES = [
    "openid",
    "conve:battery_charge_level",
    "conve:brake_status",
    "conve:climatization_start_stop",
    "conve:command_accessibility",
    "conve:commands",
    "conve:diagnostics_engine_status",
    "conve:diagnostics_workshop",
    "conve:doors_status",
    "conve:engine_status",
    "conve:fuel_status",
    "conve:lock_status",
    "conve:odometer_status",
    "conve:trip_statistics",
    "conve:tyre_status",
    "conve:vehicle_relation",
    "conve:warnings",
    "conve:windows_status",
    "energy:capability:read",
    "energy:state:read",
]

# Deprecated: use `get_scopes(restricted=True)` instead. See `DEFAULT_SCOPES`.
ALL_SCOPES = [
    *DEFAULT_SCOPES,
    RestrictedScope.LOCK.value,
    RestrictedScope.UNLOCK.value,
    RestrictedScope.ENGINE_START_STOP.value,
    RestrictedScope.HONK_FLASH.value,
    RestrictedScope.LOCATION.value,
]
