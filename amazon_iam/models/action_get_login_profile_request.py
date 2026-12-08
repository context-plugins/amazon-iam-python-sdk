from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetLoginProfileRequest(SdkBaseModel):
    action: Literal["GetLoginProfile"] = Field(default="GetLoginProfile", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The name of the user whose login profile you want to retrieve. This parameter is optional. If no user name is
    included, it defaults to the principal making the request. When you make this request with root user credentials,
    you must use an AssumeRoot session to omit the user name. This parameter allows (through its regex pattern) a string
    of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of
    the following characters: _+=,.@-"""


class ActionGetLoginProfileRequestDict(TypedDict):
    action: Literal["GetLoginProfile"]
    version: Literal["2010-05-08"]
    user_name: NotRequired[str]
