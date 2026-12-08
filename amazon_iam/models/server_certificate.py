from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .server_certificate_metadata import ServerCertificateMetadata, ServerCertificateMetadataDict
from .tag_model import TagModel, TagModelDict


class ServerCertificate(SdkBaseModel):
    server_certificate_metadata: ServerCertificateMetadata = Field(alias="ServerCertificateMetadata")
    certificate_body: str = Field(alias="CertificateBody")
    """The contents of the public key certificate."""

    certificate_chain: Optional[str] = Field(default=UNSET, alias="CertificateChain")
    """The contents of the public key certificate chain."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags that are attached to the server certificate. For more information about tagging, see Tagging IAM
    resources in the IAM User Guide."""


class ServerCertificateDict(TypedDict):
    server_certificate_metadata: ServerCertificateMetadataDict
    certificate_body: str
    certificate_chain: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
