from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assumed_role_user import AssumedRoleUser, AssumedRoleUserDict
from .credentials import Credentials, CredentialsDict


class AssumeRoleWithWebIdentityResponse(SdkBaseModel):
    credentials: Optional[Credentials] = Field(default=UNSET, alias="Credentials")
    subject_from_web_identity_token: Optional[str] = Field(default=UNSET, alias="SubjectFromWebIdentityToken")
    """The unique user identifier that is returned by the identity provider. This identifier is associated with the
    WebIdentityToken that was submitted with the AssumeRoleWithWebIdentity call. The identifier is typically unique to
    the user and the application that acquired the WebIdentityToken (pairwise identifier). For OpenID Connect ID tokens,
    this field contains the value returned by the identity provider as the token's sub (Subject) claim."""

    assumed_role_user: Optional[AssumedRoleUser] = Field(default=UNSET, alias="AssumedRoleUser")
    packed_policy_size: Optional[int] = Field(default=UNSET, alias="PackedPolicySize")
    """A percentage value that indicates the packed size of the session policies and session tags combined passed in the
    request. The request fails if the packed size is greater than 100 percent, which means the policies and tags
    exceeded the allowed space."""

    provider: Optional[str] = Field(default=UNSET, alias="Provider")
    """The issuing authority of the web identity token presented. For OpenID Connect ID tokens, this contains the value
    of the iss field. For OAuth 2.0 access tokens, this contains the value of the ProviderId parameter that was passed
    in the AssumeRoleWithWebIdentity request."""

    audience: Optional[str] = Field(default=UNSET, alias="Audience")
    """The intended audience (also known as client ID) of the web identity token. This is traditionally the client
    identifier issued to the application that requested the web identity token."""

    source_identity: Optional[str] = Field(default=UNSET, alias="SourceIdentity")
    """The value of the source identity that is returned in the JSON web token (JWT) from the identity provider. You can
    require users to set a source identity value when they assume a role. You do this by using the sts:SourceIdentity
    condition key in a role trust policy. That way, actions that are taken with the role are associated with that user.
    After the source identity is set, the value cannot be changed. It is present in the request for all actions that are
    taken by the role and persists across chained role sessions. You can configure your identity provider to use an
    attribute associated with y"""

    session_token_utilization: Optional[int] = Field(default=UNSET, alias="SessionTokenUtilization")
    session_token_size: Optional[int] = Field(default=UNSET, alias="SessionTokenSize")


class AssumeRoleWithWebIdentityResponseDict(TypedDict):
    credentials: NotRequired[CredentialsDict]
    subject_from_web_identity_token: NotRequired[str]
    assumed_role_user: NotRequired[AssumedRoleUserDict]
    packed_policy_size: NotRequired[int]
    provider: NotRequired[str]
    audience: NotRequired[str]
    source_identity: NotRequired[str]
    session_token_utilization: NotRequired[int]
    session_token_size: NotRequired[int]
