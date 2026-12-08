from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateRoleDescriptionRequest(SdkBaseModel):
    role_name: str = Field(alias="RoleName")
    """The name of the role that you want to modify."""

    description: str = Field(alias="Description")
    """The new description that you want to apply to the specified role."""


class UpdateRoleDescriptionRequestDict(TypedDict):
    role_name: str
    description: str
