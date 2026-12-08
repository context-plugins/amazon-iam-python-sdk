from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_specific_credential_metadata import (
    ServiceSpecificCredentialMetadata,
    ServiceSpecificCredentialMetadataDict,
)


class ListServiceSpecificCredentialsResponse(SdkBaseModel):
    service_specific_credentials: Optional[list[ServiceSpecificCredentialMetadata]] = Field(
        default=UNSET, alias="ServiceSpecificCredentials"
    )
    """A list of structures that each contain details about a service-specific credential."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """When IsTruncated is true, this element is present and contains the value to use for the Marker parameter in a
    subsequent pagination request."""

    is_truncated: Optional[bool] = Field(default=UNSET, alias="IsTruncated")
    """A flag that indicates whether there are more items to return. If your results were truncated, you can make a
    subsequent pagination request using the Marker request parameter to retrieve more items."""


class ListServiceSpecificCredentialsResponseDict(TypedDict):
    service_specific_credentials: NotRequired[list[ServiceSpecificCredentialMetadataDict]]
    marker: NotRequired[str]
    is_truncated: NotRequired[bool]
