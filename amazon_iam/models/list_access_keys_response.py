from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_key_metadata import AccessKeyMetadata, AccessKeyMetadataDict


class ListAccessKeysResponse(SdkBaseModel):
    access_key_metadata: list[AccessKeyMetadata] = Field(alias="AccessKeyMetadata")
    """A list of objects containing metadata about the access keys."""

    is_truncated: Optional[bool] = Field(default=UNSET, alias="IsTruncated")
    """A flag that indicates whether there are more items to return. If your results were truncated, you can make a
    subsequent pagination request using the Marker request parameter to retrieve more items. Note that IAM might return
    fewer than the MaxItems number of results even when there are more results available. We recommend that you check
    IsTruncated after every call to ensure that you receive all your results."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """When IsTruncated is true, this element is present and contains the value to use for the Marker parameter in a
    subsequent pagination request."""


class ListAccessKeysResponseDict(TypedDict):
    access_key_metadata: list[AccessKeyMetadataDict]
    is_truncated: NotRequired[bool]
    marker: NotRequired[str]
