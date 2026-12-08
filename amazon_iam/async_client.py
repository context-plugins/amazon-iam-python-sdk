from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.access_keys import AsyncAccessKeys
from .apis.account_password_policy import AsyncAccountPasswordPolicy
from .apis.crl import AsyncCrl
from .apis.delegation_request_api import AsyncDelegationRequestApi
from .apis.disable import AsyncDisable
from .apis.enable import AsyncEnable
from .apis.group_policy import AsyncGroupPolicy
from .apis.groups import AsyncGroups
from .apis.instance_profile_api import AsyncInstanceProfileApi
from .apis.login_profile_api import AsyncLoginProfileApi
from .apis.mfa_device_api import AsyncMfaDeviceApi
from .apis.open_id_connect_provider import AsyncOpenIdConnectProvider
from .apis.operations import AsyncOperations
from .apis.policies import AsyncPolicies
from .apis.policy_version_api import AsyncPolicyVersionApi
from .apis.profile import AsyncProfile
from .apis.role_policy import AsyncRolePolicy
from .apis.roles import AsyncRoles
from .apis.saml_provider import AsyncSamlProvider
from .apis.server_certificate_api import AsyncServerCertificateApi
from .apis.service_last_accessed_detail import AsyncServiceLastAccessedDetail
from .apis.service_specific_credential_api import AsyncServiceSpecificCredentialApi
from .apis.signing_certificate_api import AsyncSigningCertificateApi
from .apis.ssh_public_key_api import AsyncSshPublicKeyApi
from .apis.trustanchor import AsyncTrustanchor
from .apis.user_policy import AsyncUserPolicy
from .apis.users import AsyncUsers
from .apis.virtual_mfa_device_api import AsyncVirtualMfaDeviceApi
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonIamClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonIamClient(BaseAmazonIamClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def access_keys(self) -> AsyncAccessKeys:
        return AsyncAccessKeys(self._raw_client, self._server, self._auth)

    @cached_property
    def account_password_policy(self) -> AsyncAccountPasswordPolicy:
        return AsyncAccountPasswordPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def crl(self) -> AsyncCrl:
        return AsyncCrl(self._raw_client, self._server, self._auth)

    @cached_property
    def delegation_request_api(self) -> AsyncDelegationRequestApi:
        return AsyncDelegationRequestApi(self._raw_client, self._server, self._auth)

    @cached_property
    def disable(self) -> AsyncDisable:
        return AsyncDisable(self._raw_client, self._server, self._auth)

    @cached_property
    def enable(self) -> AsyncEnable:
        return AsyncEnable(self._raw_client, self._server, self._auth)

    @cached_property
    def group_policy(self) -> AsyncGroupPolicy:
        return AsyncGroupPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def groups(self) -> AsyncGroups:
        return AsyncGroups(self._raw_client, self._server, self._auth)

    @cached_property
    def instance_profile_api(self) -> AsyncInstanceProfileApi:
        return AsyncInstanceProfileApi(self._raw_client, self._server, self._auth)

    @cached_property
    def login_profile_api(self) -> AsyncLoginProfileApi:
        return AsyncLoginProfileApi(self._raw_client, self._server, self._auth)

    @cached_property
    def mfa_device_api(self) -> AsyncMfaDeviceApi:
        return AsyncMfaDeviceApi(self._raw_client, self._server, self._auth)

    @cached_property
    def open_id_connect_provider(self) -> AsyncOpenIdConnectProvider:
        return AsyncOpenIdConnectProvider(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def policies(self) -> AsyncPolicies:
        return AsyncPolicies(self._raw_client, self._server, self._auth)

    @cached_property
    def policy_version_api(self) -> AsyncPolicyVersionApi:
        return AsyncPolicyVersionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def profile(self) -> AsyncProfile:
        return AsyncProfile(self._raw_client, self._server, self._auth)

    @cached_property
    def role_policy(self) -> AsyncRolePolicy:
        return AsyncRolePolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def roles(self) -> AsyncRoles:
        return AsyncRoles(self._raw_client, self._server, self._auth)

    @cached_property
    def saml_provider(self) -> AsyncSamlProvider:
        return AsyncSamlProvider(self._raw_client, self._server, self._auth)

    @cached_property
    def server_certificate_api(self) -> AsyncServerCertificateApi:
        return AsyncServerCertificateApi(self._raw_client, self._server, self._auth)

    @cached_property
    def service_last_accessed_detail(self) -> AsyncServiceLastAccessedDetail:
        return AsyncServiceLastAccessedDetail(self._raw_client, self._server, self._auth)

    @cached_property
    def service_specific_credential_api(self) -> AsyncServiceSpecificCredentialApi:
        return AsyncServiceSpecificCredentialApi(self._raw_client, self._server, self._auth)

    @cached_property
    def signing_certificate_api(self) -> AsyncSigningCertificateApi:
        return AsyncSigningCertificateApi(self._raw_client, self._server, self._auth)

    @cached_property
    def ssh_public_key_api(self) -> AsyncSshPublicKeyApi:
        return AsyncSshPublicKeyApi(self._raw_client, self._server, self._auth)

    @cached_property
    def trustanchor(self) -> AsyncTrustanchor:
        return AsyncTrustanchor(self._raw_client, self._server, self._auth)

    @cached_property
    def user_policy(self) -> AsyncUserPolicy:
        return AsyncUserPolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def users(self) -> AsyncUsers:
        return AsyncUsers(self._raw_client, self._server, self._auth)

    @cached_property
    def virtual_mfa_device_api(self) -> AsyncVirtualMfaDeviceApi:
        return AsyncVirtualMfaDeviceApi(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonIamClient
