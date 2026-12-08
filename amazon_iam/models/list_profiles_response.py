from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .profile_detail import ProfileDetail, ProfileDetailDict


class ListProfilesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token that indicates where the output should continue from, if a previous request did not show all results. To
    get the next results, make the request again with this value."""

    profiles: Optional[list[ProfileDetail]] = UNSET
    """A list of profiles."""


class ListProfilesResponseDict(TypedDict):
    next_token: NotRequired[str]
    profiles: NotRequired[list[ProfileDetailDict]]
