from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class MfaDevice(SdkBaseModel):
    user_name: str = Field(alias="UserName")
    """The user with whom the MFA device is associated."""

    serial_number: str = Field(alias="SerialNumber")
    """The serial number that uniquely identifies the MFA device. For virtual MFA devices, the serial number is the
    device ARN."""

    enable_date: RFC3339DateTime = Field(alias="EnableDate")
    """The date when the MFA device was enabled for the user."""


class MfaDeviceDict(TypedDict):
    user_name: str
    serial_number: str
    enable_date: RFC3339DateTime
