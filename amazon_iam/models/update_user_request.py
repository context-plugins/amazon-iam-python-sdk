from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateUserRequest(SdkBaseModel):
    user_name: str = Field(alias="UserName")
    """Name of the user to update. If you're changing the name of the user, this is the original user name. This
    parameter allows (through its regex pattern) a string of characters consisting of upper and lowercase alphanumeric
    characters with no spaces. You can also include any of the following characters: _+=,.@-"""

    new_path: Optional[str] = Field(default=UNSET, alias="NewPath")
    r"""New path for the IAM user. Include this parameter only if you're changing the user's path. This parameter allows
    (through its regex pattern) a string of characters consisting of either a forward slash (/) by itself or a string
    that must begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (\u0021)
    through the DEL character (\u007F), including most punctuation characters, digits, and upper and lowercased
    letters."""

    new_user_name: Optional[str] = Field(default=UNSET, alias="NewUserName")
    """New name for the user. Include this parameter only if you're changing the user's name. IAM user, group, role, and
    policy names must be unique within the account. Names are not distinguished by case. For example, you cannot create
    resources named both "MyResource" and "myresource"."""


class UpdateUserRequestDict(TypedDict):
    user_name: str
    new_path: NotRequired[str]
    new_user_name: NotRequired[str]
