from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PolicyUser(SdkBaseModel):
    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The name (friendly name, not ARN) identifying the user."""

    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """The stable and unique string identifying the user. For more information about IDs, see IAM identifiers in the IAM
    User Guide."""


class PolicyUserDict(TypedDict):
    user_name: NotRequired[str]
    user_id: NotRequired[str]
