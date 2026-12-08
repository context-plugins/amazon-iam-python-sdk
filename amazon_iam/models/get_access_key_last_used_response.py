from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_key_last_used import AccessKeyLastUsed, AccessKeyLastUsedDict


class GetAccessKeyLastUsedResponse(SdkBaseModel):
    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The name of the IAM user that owns this access key."""

    access_key_last_used: Optional[AccessKeyLastUsed] = Field(default=UNSET, alias="AccessKeyLastUsed")


class GetAccessKeyLastUsedResponseDict(TypedDict):
    user_name: NotRequired[str]
    access_key_last_used: NotRequired[AccessKeyLastUsedDict]
