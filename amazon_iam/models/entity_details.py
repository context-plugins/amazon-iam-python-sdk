from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .entity_info import EntityInfo, EntityInfoDict


class EntityDetails(SdkBaseModel):
    entity_info: EntityInfo = Field(alias="EntityInfo")
    last_authenticated: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastAuthenticated")
    """The date and time, in ISO 8601 date-time format, when the authenticated entity last attempted to access Amazon
    Web Services. Amazon Web Services does not report unauthenticated requests. This field is null if no IAM entities
    attempted to access the service within the tracking period."""


class EntityDetailsDict(TypedDict):
    entity_info: EntityInfoDict
    last_authenticated: NotRequired[RFC3339DateTime]
