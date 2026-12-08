from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .rolesanywhere_tag import RolesanywhereTag, RolesanywhereTagDict


class TagResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The ARN of the resource."""

    tags: list[RolesanywhereTag]
    """The tags to attach to the resource."""


class TagResourceRequestDict(TypedDict):
    resource_arn: str
    tags: list[RolesanywhereTagDict]
