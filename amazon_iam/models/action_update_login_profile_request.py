from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionUpdateLoginProfileRequest(SdkBaseModel):
    action: Literal["UpdateLoginProfile"] = Field(default="UpdateLoginProfile", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: str = Field(alias="UserName")
    """The name of the user whose password you want to update. This parameter allows (through its regex pattern) a
    string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include
    any of the following characters: _+=,.@-"""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    r"""The new password for the specified IAM user. The regex pattern used to validate this parameter is a string of
    characters consisting of the following: Any printable ASCII character ranging from the space character (\u0020)
    through the end of the ASCII character range The printable characters in the Basic Latin and Latin-1 Supplement
    character set (through \u00FF) The special characters tab (\u0009), line feed (\u000A), and carriage return (\u000D)
    However, the format can be further restricted by the account administrator by setting a password policy on the
    Amazon Web Services account. For more"""

    password_reset_required: Optional[bool] = Field(default=UNSET, alias="PasswordResetRequired")
    """Allows this new password to be used only once by requiring the specified IAM user to set a new password on next
    sign-in."""


class ActionUpdateLoginProfileRequestDict(TypedDict):
    action: Literal["UpdateLoginProfile"]
    version: Literal["2010-05-08"]
    user_name: str
    password: NotRequired[str]
    password_reset_required: NotRequired[bool]
