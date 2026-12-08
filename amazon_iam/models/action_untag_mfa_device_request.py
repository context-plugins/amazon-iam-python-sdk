from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionUntagMfaDeviceRequest(SdkBaseModel):
    action: Literal["UntagMFADevice"] = Field(default="UntagMFADevice", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    serial_number: str = Field(alias="SerialNumber")
    """The unique identifier for the IAM virtual MFA device from which you want to remove tags. For virtual MFA devices,
    the serial number is the same as the ARN. This parameter allows (through its regex pattern) a string of characters
    consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following
    characters: _+=,.@-"""

    tag_keys: list[str] = Field(alias="TagKeys")
    """A list of key names as a simple array of strings. The tags with matching keys are removed from the specified
    instance profile."""


class ActionUntagMfaDeviceRequestDict(TypedDict):
    action: Literal["UntagMFADevice"]
    version: Literal["2010-05-08"]
    serial_number: str
    tag_keys: list[str]
