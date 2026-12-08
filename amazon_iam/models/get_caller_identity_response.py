from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetCallerIdentityResponse(SdkBaseModel):
    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """The unique identifier of the calling entity. The exact value depends on the type of entity that is making the
    call. The values returned are those listed in the aws:userid column in the Principal table found on the Policy
    Variables reference page in the IAM User Guide."""

    account: Optional[str] = Field(default=UNSET, alias="Account")
    """The Amazon Web Services account ID number of the account that owns or contains the calling entity."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Web Services ARN associated with the calling entity."""


class GetCallerIdentityResponseDict(TypedDict):
    user_id: NotRequired[str]
    account: NotRequired[str]
    arn: NotRequired[str]
