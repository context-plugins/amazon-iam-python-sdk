from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .server_certificate_metadata import ServerCertificateMetadata, ServerCertificateMetadataDict


class ListServerCertificatesResponse(SdkBaseModel):
    server_certificate_metadata_list: list[ServerCertificateMetadata] = Field(alias="ServerCertificateMetadataList")
    """A list of server certificates."""

    is_truncated: Optional[bool] = Field(default=UNSET, alias="IsTruncated")
    """A flag that indicates whether there are more items to return. If your results were truncated, you can make a
    subsequent pagination request using the Marker request parameter to retrieve more items. Note that IAM might return
    fewer than the MaxItems number of results even when there are more results available. We recommend that you check
    IsTruncated after every call to ensure that you receive all your results."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """When IsTruncated is true, this element is present and contains the value to use for the Marker parameter in a
    subsequent pagination request."""


class ListServerCertificatesResponseDict(TypedDict):
    server_certificate_metadata_list: list[ServerCertificateMetadataDict]
    is_truncated: NotRequired[bool]
    marker: NotRequired[str]
