from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .server_certificate_metadata import ServerCertificateMetadata, ServerCertificateMetadataDict
from .tag_model import TagModel, TagModelDict


class UploadServerCertificateResponse(SdkBaseModel):
    server_certificate_metadata: Optional[ServerCertificateMetadata] = Field(
        default=UNSET, alias="ServerCertificateMetadata"
    )
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags that are attached to the new IAM server certificate. The returned list of tags is sorted by tag
    key. For more information about tagging, see Tagging IAM resources in the IAM User Guide."""


class UploadServerCertificateResponseDict(TypedDict):
    server_certificate_metadata: NotRequired[ServerCertificateMetadataDict]
    tags: NotRequired[list[TagModelDict]]
