from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagMfaDeviceRequest(SdkBaseModel):
    serial_number: str = Field(alias="SerialNumber")
    """The unique identifier for the IAM virtual MFA device from which you want to remove tags. For virtual MFA devices,
    the serial number is the same as the ARN. This parameter allows (through its regex pattern) a string of characters
    consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following
    characters: _+=,.@-"""

    tag_keys: list[str] = Field(alias="TagKeys")
    """A list of key names as a simple array of strings. The tags with matching keys are removed from the specified
    instance profile."""


class UntagMfaDeviceRequestDict(TypedDict):
    serial_number: str
    tag_keys: list[str]
