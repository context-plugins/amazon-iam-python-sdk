from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionCreateOpenIdConnectProviderRequest(SdkBaseModel):
    action: Literal["CreateOpenIDConnectProvider"] = Field(default="CreateOpenIDConnectProvider", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    url: str = Field(alias="Url")
    """The URL of the identity provider. The URL must begin with https:// and should correspond to the iss claim in the
    provider's OpenID Connect ID tokens. Per the OIDC standard, path components are allowed but query parameters are
    not. Typically the URL consists of only a hostname, like https://server.example.org or https://example.com. The URL
    should not contain a port number. You cannot register the same provider multiple times in a single Amazon Web
    Services account. If you try to submit a URL that has already been used for an OpenID Connect provider in the Amazon
    Web Services account, you will"""

    client_id_list: Optional[list[str]] = Field(default=UNSET, alias="ClientIDList")
    """Provides a list of client IDs, also known as audiences. When a mobile or web app registers with an OpenID Connect
    provider, they establish a value that identifies the application. This is the value that's sent as the client_id
    parameter on OAuth requests. You can register multiple client IDs with the same provider. For example, you might
    have multiple applications that use the same OIDC provider. You cannot register more than 100 client IDs with a
    single IAM OIDC provider. There is no defined format for a client ID. The CreateOpenIDConnectProviderRequest
    operation accepts client IDs up to 255"""

    thumbprint_list: Optional[list[str]] = Field(default=UNSET, alias="ThumbprintList")
    """A list of server certificate thumbprints for the OpenID Connect (OIDC) identity provider's server certificates.
    Typically this list includes only one entry. However, IAM lets you have up to five thumbprints for an OIDC provider.
    This lets you maintain multiple thumbprints if the identity provider is rotating certificates. This parameter is
    optional. If it is not included, IAM will retrieve and use the top intermediate certificate authority (CA)
    thumbprint of the OpenID Connect identity provider server certificate. The server certificate thumbprint is the
    hex-encoded SHA-1 hash value of the X.5"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags that you want to attach to the new IAM OpenID Connect (OIDC) provider. Each tag consists of a key
    name and an associated value. For more information about tagging, see Tagging IAM resources in the IAM User Guide.
    If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails
    and the resource is not created."""


class ActionCreateOpenIdConnectProviderRequestDict(TypedDict):
    action: Literal["CreateOpenIDConnectProvider"]
    version: Literal["2010-05-08"]
    url: str
    client_id_list: NotRequired[list[str]]
    thumbprint_list: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
