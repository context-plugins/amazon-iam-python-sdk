from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .virtual_mfa_device import VirtualMfaDevice, VirtualMfaDeviceDict


class CreateVirtualMfaDeviceResponse(SdkBaseModel):
    virtual_mfa_device: VirtualMfaDevice = Field(alias="VirtualMFADevice")


class CreateVirtualMfaDeviceResponseDict(TypedDict):
    virtual_mfa_device: VirtualMfaDeviceDict
