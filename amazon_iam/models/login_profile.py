from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class LoginProfile(SdkBaseModel):
    user_name: str = Field(alias="UserName")
    """The name of the user, which can be used for signing in to the Amazon Web Services Management Console."""

    create_date: RFC3339DateTime = Field(alias="CreateDate")
    """The date when the password for the user was created."""

    password_reset_required: Optional[bool] = Field(default=UNSET, alias="PasswordResetRequired")
    """Specifies whether the user is required to set a new password on next sign-in."""


class LoginProfileDict(TypedDict):
    user_name: str
    create_date: RFC3339DateTime
    password_reset_required: NotRequired[bool]
