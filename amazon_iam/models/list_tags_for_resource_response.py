from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rolesanywhere_tag import RolesanywhereTag, RolesanywhereTagDict


class ListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[list[RolesanywhereTag]] = UNSET
    """A list of tags attached to the resource."""


class ListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[list[RolesanywhereTagDict]]
