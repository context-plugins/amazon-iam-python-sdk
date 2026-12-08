from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagMfaDeviceRequest(SdkBaseModel):
    serial_number: str = Field(alias="SerialNumber")
    """The unique identifier for the IAM virtual MFA device to which you want to add tags. For virtual MFA devices, the
    serial number is the same as the ARN. This parameter allows (through its regex pattern) a string of characters
    consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following
    characters: _+=,.@-"""

    tags: list[TagModel] = Field(alias="Tags")
    """The list of tags that you want to attach to the IAM virtual MFA device. Each tag consists of a key name and an
    associated value."""


class TagMfaDeviceRequestDict(TypedDict):
    serial_number: str
    tags: list[TagModelDict]
