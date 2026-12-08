from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveRoleFromInstanceProfileRequest(SdkBaseModel):
    instance_profile_name: str = Field(alias="InstanceProfileName")
    """The name of the instance profile to update. This parameter allows (through its regex pattern) a string of
    characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the
    following characters: _+=,.@-"""

    role_name: str = Field(alias="RoleName")
    """The name of the role to remove. This parameter allows (through its regex pattern) a string of characters
    consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the following
    characters: _+=,.@-"""


class RemoveRoleFromInstanceProfileRequestDict(TypedDict):
    instance_profile_name: str
    role_name: str
