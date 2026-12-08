from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetRoleRequest(SdkBaseModel):
    role_name: str = Field(alias="RoleName")
    """The name of the IAM role to get information about. This parameter allows (through its regex pattern) a string of
    characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the
    following characters: _+=,.@-"""


class GetRoleRequestDict(TypedDict):
    role_name: str
