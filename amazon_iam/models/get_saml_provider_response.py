from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.assertion_encryption_mode import AssertionEncryptionModeOrStr
from .saml_private_key import SamlPrivateKey, SamlPrivateKeyDict
from .tag_model import TagModel, TagModelDict


class GetSamlProviderResponse(SdkBaseModel):
    saml_provider_uuid: Optional[str] = Field(default=UNSET, alias="SAMLProviderUUID")
    """The unique identifier assigned to the SAML provider."""

    saml_metadata_document: Optional[str] = Field(default=UNSET, alias="SAMLMetadataDocument")
    """The XML metadata document that includes information about an identity provider."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time when the SAML provider was created."""

    valid_until: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidUntil")
    """The expiration date and time for the SAML provider."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags that are attached to the specified IAM SAML provider. The returned list of tags is sorted by tag
    key. For more information about tagging, see Tagging IAM resources in the IAM User Guide."""

    assertion_encryption_mode: Optional[AssertionEncryptionModeOrStr] = Field(
        default=UNSET, alias="AssertionEncryptionMode"
    )
    """Specifies the encryption setting for the SAML provider."""

    private_key_list: Optional[list[SamlPrivateKey]] = Field(default=UNSET, alias="PrivateKeyList")
    """The private key metadata for the SAML provider."""


class GetSamlProviderResponseDict(TypedDict):
    saml_provider_uuid: NotRequired[str]
    saml_metadata_document: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
    valid_until: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
    assertion_encryption_mode: NotRequired[AssertionEncryptionModeOrStr]
    private_key_list: NotRequired[list[SamlPrivateKeyDict]]
