from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .group import Group, GroupDict


class CreateGroupResponse(SdkBaseModel):
    group: Group = Field(alias="Group")


class CreateGroupResponseDict(TypedDict):
    group: GroupDict
