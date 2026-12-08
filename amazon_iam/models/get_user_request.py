from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetUserRequest(SdkBaseModel):
    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The name of the user to get information about. This parameter is optional. If it is not included, it defaults to
    the user making the request. This parameter allows (through its regex pattern) a string of characters consisting of
    upper and lowercase alphanumeric characters with no spaces. You can also include any of the following characters:
    _+=,.@-"""


class GetUserRequestDict(TypedDict):
    user_name: NotRequired[str]
