from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class TrackedActionLastAccessed(SdkBaseModel):
    action_name: Optional[str] = Field(default=UNSET, alias="ActionName")
    """The name of the tracked action to which access was attempted. Tracked actions are actions that report activity to
    IAM."""

    last_accessed_entity: Optional[str] = Field(default=UNSET, alias="LastAccessedEntity")
    last_accessed_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastAccessedTime")
    """The date and time, in ISO 8601 date-time format, when an authenticated entity most recently attempted to access
    the tracked service. Amazon Web Services does not report unauthenticated requests. This field is null if no IAM
    entities attempted to access the service within the tracking period."""

    last_accessed_region: Optional[str] = Field(default=UNSET, alias="LastAccessedRegion")
    """The Region from which the authenticated entity (user or role) last attempted to access the tracked action. Amazon
    Web Services does not report unauthenticated requests. This field is null if no IAM entities attempted to access the
    service within the tracking period."""


class TrackedActionLastAccessedDict(TypedDict):
    action_name: NotRequired[str]
    last_accessed_entity: NotRequired[str]
    last_accessed_time: NotRequired[RFC3339DateTime]
    last_accessed_region: NotRequired[str]
