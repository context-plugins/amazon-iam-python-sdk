from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteServiceLinkedRoleRequest(SdkBaseModel):
    role_name: str = Field(alias="RoleName")
    """The name of the service-linked role to be deleted."""


class DeleteServiceLinkedRoleRequestDict(TypedDict):
    role_name: str
