from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.access_keys import AccessKeys
from .apis.account_password_policy import AccountPasswordPolicy
from .apis.crl import Crl
from .apis.delegation_request_api import DelegationRequestApi
from .apis.disable import Disable
from .apis.enable import Enable
from .apis.group_policy import GroupPolicy
from .apis.groups import Groups
from .apis.instance_profile_api import InstanceProfileApi
from .apis.login_profile_api import LoginProfileApi
from .apis.mfa_device_api import MfaDeviceApi
from .apis.open_id_connect_provider import OpenIdConnectProvider
from .apis.operations import Operations
from .apis.policies import Policies
from .apis.policy_version_api import PolicyVersionApi
from .apis.profile import Profile
from .apis.role_policy import RolePolicy
from .apis.roles import Roles
from .apis.saml_provider import SamlProvider
from .apis.server_certificate_api import ServerCertificateApi
from .apis.service_last_accessed_detail import ServiceLastAccessedDetail
from .apis.service_specific_credential_api import ServiceSpecificCredentialApi
from .apis.signing_certificate_api import SigningCertificateApi
from .apis.ssh_public_key_api import SshPublicKeyApi
from .apis.trustanchor import Trustanchor
from .apis.user_policy import UserPolicy
from .apis.users import Users
from .apis.virtual_mfa_device_api import VirtualMfaDeviceApi
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonIamClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonIamClient(BaseAmazonIamClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonIamClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_IAM_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def access_keys(self) -> AccessKeys:
        return AccessKeys(self._raw_client, self._server, self._auth)

    @cached_property
    def account_password_policy(self) -> AccountPasswordPolicy:
        return AccountPasswordPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def crl(self) -> Crl:
        return Crl(self._raw_client, self._server, self._auth)

    @cached_property
    def delegation_request_api(self) -> DelegationRequestApi:
        return DelegationRequestApi(self._raw_client, self._server, self._auth)

    @cached_property
    def disable(self) -> Disable:
        return Disable(self._raw_client, self._server, self._auth)

    @cached_property
    def enable(self) -> Enable:
        return Enable(self._raw_client, self._server, self._auth)

    @cached_property
    def group_policy(self) -> GroupPolicy:
        return GroupPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def groups(self) -> Groups:
        return Groups(self._raw_client, self._server, self._auth)

    @cached_property
    def instance_profile_api(self) -> InstanceProfileApi:
        return InstanceProfileApi(self._raw_client, self._server, self._auth)

    @cached_property
    def login_profile_api(self) -> LoginProfileApi:
        return LoginProfileApi(self._raw_client, self._server, self._auth)

    @cached_property
    def mfa_device_api(self) -> MfaDeviceApi:
        return MfaDeviceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def open_id_connect_provider(self) -> OpenIdConnectProvider:
        return OpenIdConnectProvider(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def policies(self) -> Policies:
        return Policies(self._raw_client, self._server, self._auth)

    @cached_property
    def policy_version_api(self) -> PolicyVersionApi:
        return PolicyVersionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def profile(self) -> Profile:
        return Profile(self._raw_client, self._server, self._auth)

    @cached_property
    def role_policy(self) -> RolePolicy:
        return RolePolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def roles(self) -> Roles:
        return Roles(self._raw_client, self._server, self._auth)

    @cached_property
    def saml_provider(self) -> SamlProvider:
        return SamlProvider(self._raw_client, self._server, self._auth)

    @cached_property
    def server_certificate_api(self) -> ServerCertificateApi:
        return ServerCertificateApi(self._raw_client, self._server, self._auth)

    @cached_property
    def service_last_accessed_detail(self) -> ServiceLastAccessedDetail:
        return ServiceLastAccessedDetail(self._raw_client, self._server, self._auth)

    @cached_property
    def service_specific_credential_api(self) -> ServiceSpecificCredentialApi:
        return ServiceSpecificCredentialApi(self._raw_client, self._server, self._auth)

    @cached_property
    def signing_certificate_api(self) -> SigningCertificateApi:
        return SigningCertificateApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ssh_public_key_api(self) -> SshPublicKeyApi:
        return SshPublicKeyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def trustanchor(self) -> Trustanchor:
        return Trustanchor(self._raw_client, self._server, self._auth)

    @cached_property
    def user_policy(self) -> UserPolicy:
        return UserPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def users(self) -> Users:
        return Users(self._raw_client, self._server, self._auth)

    @cached_property
    def virtual_mfa_device_api(self) -> VirtualMfaDeviceApi:
        return VirtualMfaDeviceApi(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonIamClient
