from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteVirtualMfaDeviceRequest(SdkBaseModel):
    action: Literal["DeleteVirtualMFADevice"] = Field(default="DeleteVirtualMFADevice", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    serial_number: str = Field(alias="SerialNumber")
    """The serial number that uniquely identifies the MFA device. For virtual MFA devices, the serial number is the same
    as the ARN. This parameter allows (through its regex pattern) a string of characters consisting of upper and
    lowercase alphanumeric characters with no spaces. You can also include any of the following characters: =,.@:/-"""


class ActionDeleteVirtualMfaDeviceRequestDict(TypedDict):
    action: Literal["DeleteVirtualMFADevice"]
    version: Literal["2010-05-08"]
    serial_number: str
