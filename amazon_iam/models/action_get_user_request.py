from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetUserRequest(SdkBaseModel):
    action: Literal["GetUser"] = Field(default="GetUser", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The name of the user to get information about. This parameter is optional. If it is not included, it defaults to
    the user making the request. This parameter allows (through its regex pattern) a string of characters consisting of
    upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters:
    _+=,.@-"""


class ActionGetUserRequestDict(TypedDict):
    action: Literal["GetUser"]
    version: Literal["2010-05-08"]
    user_name: NotRequired[str]
