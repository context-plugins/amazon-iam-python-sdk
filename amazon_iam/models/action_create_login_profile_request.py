from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCreateLoginProfileRequest(SdkBaseModel):
    action: Literal["CreateLoginProfile"] = Field(default="CreateLoginProfile", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The name of the IAM user to create a password for. The user must already exist. This parameter is optional. If no
    user name is included, it defaults to the principal making the request. When you make this request with root user
    credentials, you must use an AssumeRoot session to omit the user name. This parameter allows (through its regex
    pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can
    also include any of the following characters: _+=,.@-"""

    password: Optional[str] = Field(default=UNSET, alias="Password")
    r"""The new password for the user. This parameter must be omitted when you make the request with an AssumeRoot
    session. It is required in all other cases. The regex pattern that is used to validate this parameter is a string of
    characters. That string can include almost any printable ASCII character from the space (\u0020) through the end of
    the ASCII character range (\u00FF). You can also include the tab (\u0009), line feed (\u000A), and carriage return
    (\u000D) characters. Any of these characters are valid in a password. However, many tools, such as the Amazon Web
    Services Management Console, mi"""

    password_reset_required: Optional[bool] = Field(default=UNSET, alias="PasswordResetRequired")
    """Specifies whether the user is required to set a new password on next sign-in."""


class ActionCreateLoginProfileRequestDict(TypedDict):
    action: Literal["CreateLoginProfile"]
    version: Literal["2010-05-08"]
    user_name: NotRequired[str]
    password: NotRequired[str]
    password_reset_required: NotRequired[bool]
