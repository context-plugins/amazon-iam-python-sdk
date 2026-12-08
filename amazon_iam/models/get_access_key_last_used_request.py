from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetAccessKeyLastUsedRequest(SdkBaseModel):
    access_key_id: str = Field(alias="AccessKeyId")
    """The identifier of an access key. This parameter allows (through its regex pattern) a string of characters that
    can consist of any upper or lowercased letter or digit."""


class GetAccessKeyLastUsedRequestDict(TypedDict):
    access_key_id: str
