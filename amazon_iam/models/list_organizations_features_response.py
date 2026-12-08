from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.enabled_feature import EnabledFeatureOrStr


class ListOrganizationsFeaturesResponse(SdkBaseModel):
    organization_id: Optional[str] = Field(default=UNSET, alias="OrganizationId")
    """The unique identifier (ID) of an organization."""

    enabled_features: Optional[list[EnabledFeatureOrStr]] = Field(default=UNSET, alias="EnabledFeatures")
    """Specifies the features that are currently available in your organization."""


class ListOrganizationsFeaturesResponseDict(TypedDict):
    organization_id: NotRequired[str]
    enabled_features: NotRequired[list[EnabledFeatureOrStr]]
