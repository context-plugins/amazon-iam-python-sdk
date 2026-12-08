from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteVirtualMfaDeviceRequest(SdkBaseModel):
    serial_number: str = Field(alias="SerialNumber")
    """The serial number that uniquely identifies the MFA device. For virtual MFA devices, the serial number is the same
    as the ARN. This parameter allows (through its regex pattern) a string of characters consisting of upper and
    lowercase alphanumeric characters with no spaces. You can also include any of the following characters: =,.@:/-"""


class DeleteVirtualMfaDeviceRequestDict(TypedDict):
    serial_number: str
