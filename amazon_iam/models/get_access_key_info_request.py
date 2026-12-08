from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetAccessKeyInfoRequest(SdkBaseModel):
    access_key_id: str = Field(alias="AccessKeyId")
    """The identifier of an access key. This parameter allows (through its regex pattern) a string of characters that
    can consist of any upper- or lowercase letter or digit."""


class GetAccessKeyInfoRequestDict(TypedDict):
    access_key_id: str
