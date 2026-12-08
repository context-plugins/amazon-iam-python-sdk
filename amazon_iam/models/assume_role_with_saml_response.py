from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assumed_role_user import AssumedRoleUser, AssumedRoleUserDict
from .credentials import Credentials, CredentialsDict


class AssumeRoleWithSamlResponse(SdkBaseModel):
    credentials: Optional[Credentials] = Field(default=UNSET, alias="Credentials")
    assumed_role_user: Optional[AssumedRoleUser] = Field(default=UNSET, alias="AssumedRoleUser")
    packed_policy_size: Optional[int] = Field(default=UNSET, alias="PackedPolicySize")
    """A percentage value that indicates the packed size of the session policies and session tags combined passed in the
    request. The request fails if the packed size is greater than 100 percent, which means the policies and tags
    exceeded the allowed space."""

    subject: Optional[str] = Field(default=UNSET, alias="Subject")
    """The value of the NameID element in the Subject element of the SAML assertion."""

    subject_type: Optional[str] = Field(default=UNSET, alias="SubjectType")
    """The format of the name ID, as defined by the Format attribute in the NameID element of the SAML assertion.
    Typical examples of the format are transient or persistent. If the format includes the prefix
    urn:oasis:names:tc:SAML:2.0:nameid-format, that prefix is removed. For example,
    urn:oasis:names:tc:SAML:2.0:nameid-format:transient is returned as transient. If the format includes any other
    prefix, the format is returned with no modifications."""

    issuer: Optional[str] = Field(default=UNSET, alias="Issuer")
    """The value of the Issuer element of the SAML assertion."""

    audience: Optional[str] = Field(default=UNSET, alias="Audience")
    """The value of the Recipient attribute of the SubjectConfirmationData element of the SAML assertion."""

    name_qualifier: Optional[str] = Field(default=UNSET, alias="NameQualifier")
    """A hash value based on the concatenation of the following: The Issuer response value. The Amazon Web Services
    account ID. The friendly name (the last part of the ARN) of the SAML provider in IAM. The combination of
    NameQualifier and Subject can be used to uniquely identify a user. The following pseudocode shows how the hash value
    is calculated: BASE64 ( SHA1 ( "https://example.com/saml" + "123456789012" + "/MySAMLIdP" ) )"""

    source_identity: Optional[str] = Field(default=UNSET, alias="SourceIdentity")
    """The value in the SourceIdentity attribute in the SAML assertion. The source identity value persists across
    chained role sessions. You can require users to set a source identity value when they assume a role. You do this by
    using the sts:SourceIdentity condition key in a role trust policy. That way, actions that are taken with the role
    are associated with that user. After the source identity is set, the value cannot be changed. It is present in the
    request for all actions that are taken by the role and persists across chained role sessions. You can configure your
    SAML identity provider to use a"""

    session_token_utilization: Optional[int] = Field(default=UNSET, alias="SessionTokenUtilization")
    session_token_size: Optional[int] = Field(default=UNSET, alias="SessionTokenSize")


class AssumeRoleWithSamlResponseDict(TypedDict):
    credentials: NotRequired[CredentialsDict]
    assumed_role_user: NotRequired[AssumedRoleUserDict]
    packed_policy_size: NotRequired[int]
    subject: NotRequired[str]
    subject_type: NotRequired[str]
    issuer: NotRequired[str]
    audience: NotRequired[str]
    name_qualifier: NotRequired[str]
    source_identity: NotRequired[str]
    session_token_utilization: NotRequired[int]
    session_token_size: NotRequired[int]
