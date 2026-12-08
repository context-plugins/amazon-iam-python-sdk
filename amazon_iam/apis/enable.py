from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.enable_crl_error import EnableCrlErrorBody, enable_crl_error_mapper
from ..errors.enable_profile_error import EnableProfileErrorBody, enable_profile_error_mapper
from ..errors.enable_trust_anchor_error import EnableTrustAnchorErrorBody, enable_trust_anchor_error_mapper
from ..models.crl_detail_response import CrlDetailResponse
from ..models.profile_detail_response import ProfileDetailResponse
from ..models.trust_anchor_detail_response import TrustAnchorDetailResponse
from ..server.server import Server


class Enable:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EnableWithRawResponse(client, server, auth)

    def enable_crl(self, crl_id: str, *, request_options: RequestOptionsOrDict | None = None) -> CrlDetailResponse:
        """Enables a certificate revocation list (CRL). When enabled, certificates stored in the CRL are unauthorized to
        receive session credentials. Required permissions: rolesanywhere:EnableCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.enable_crl(crl_id, request_options=request_options))

    def enable_profile(
        self, profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ProfileDetailResponse:
        """Enables temporary credential requests for a profile. Required permissions: rolesanywhere:EnableProfile.

        Args:
            profile_id: The unique identifier of the profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.enable_profile(profile_id, request_options=request_options))

    def enable_trust_anchor(
        self, trust_anchor_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> TrustAnchorDetailResponse:
        """Enables a trust anchor. When enabled, certificates in the trust anchor chain are authorized for trust
        validation. Required permissions: rolesanywhere:EnableTrustAnchor.

        Args:
            trust_anchor_id: The unique identifier of the trust anchor.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.enable_trust_anchor(trust_anchor_id, request_options=request_options))

    @property
    def with_raw_response(self) -> EnableWithRawResponse:
        return self._with_raw_response


class AsyncEnable:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEnableWithRawResponse(client, server, auth)

    async def enable_crl(
        self, crl_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CrlDetailResponse:
        """Enables a certificate revocation list (CRL). When enabled, certificates stored in the CRL are unauthorized to
        receive session credentials. Required permissions: rolesanywhere:EnableCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.enable_crl(crl_id, request_options=request_options))

    async def enable_profile(
        self, profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ProfileDetailResponse:
        """Enables temporary credential requests for a profile. Required permissions: rolesanywhere:EnableProfile.

        Args:
            profile_id: The unique identifier of the profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.enable_profile(profile_id, request_options=request_options))

    async def enable_trust_anchor(
        self, trust_anchor_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> TrustAnchorDetailResponse:
        """Enables a trust anchor. When enabled, certificates in the trust anchor chain are authorized for trust
        validation. Required permissions: rolesanywhere:EnableTrustAnchor.

        Args:
            trust_anchor_id: The unique identifier of the trust anchor.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.enable_trust_anchor(trust_anchor_id, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncEnableWithRawResponse:
        return self._with_raw_response


class EnableWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def enable_crl(
        self, crl_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CrlDetailResponse, EnableCrlErrorBody]:
        """Enables a certificate revocation list (CRL). When enabled, certificates stored in the CRL are unauthorized to
        receive session credentials. Required permissions: rolesanywhere:EnableCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/crl/{crlId}/enable"),
            path_params=[param[str]("crlId", crl_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CrlDetailResponse],
            error_mapper=enable_crl_error_mapper,
            request_options=request_options,
        )

    def enable_profile(
        self, profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileDetailResponse, EnableProfileErrorBody]:
        """Enables temporary credential requests for a profile. Required permissions: rolesanywhere:EnableProfile.

        Args:
            profile_id: The unique identifier of the profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/profile/{profileId}/enable"),
            path_params=[param[str]("profileId", profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ProfileDetailResponse],
            error_mapper=enable_profile_error_mapper,
            request_options=request_options,
        )

    def enable_trust_anchor(
        self, trust_anchor_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TrustAnchorDetailResponse, EnableTrustAnchorErrorBody]:
        """Enables a trust anchor. When enabled, certificates in the trust anchor chain are authorized for trust
        validation. Required permissions: rolesanywhere:EnableTrustAnchor.

        Args:
            trust_anchor_id: The unique identifier of the trust anchor.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api(
                "/trustanchor/{trustAnchorId}/enable"
            ),
            path_params=[param[str]("trustAnchorId", trust_anchor_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[TrustAnchorDetailResponse],
            error_mapper=enable_trust_anchor_error_mapper,
            request_options=request_options,
        )


class AsyncEnableWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def enable_crl(
        self, crl_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CrlDetailResponse, EnableCrlErrorBody]:
        """Enables a certificate revocation list (CRL). When enabled, certificates stored in the CRL are unauthorized to
        receive session credentials. Required permissions: rolesanywhere:EnableCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/crl/{crlId}/enable"),
            path_params=[param[str]("crlId", crl_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CrlDetailResponse],
            error_mapper=enable_crl_error_mapper,
            request_options=request_options,
        )

    async def enable_profile(
        self, profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileDetailResponse, EnableProfileErrorBody]:
        """Enables temporary credential requests for a profile. Required permissions: rolesanywhere:EnableProfile.

        Args:
            profile_id: The unique identifier of the profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/profile/{profileId}/enable"),
            path_params=[param[str]("profileId", profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ProfileDetailResponse],
            error_mapper=enable_profile_error_mapper,
            request_options=request_options,
        )

    async def enable_trust_anchor(
        self, trust_anchor_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[TrustAnchorDetailResponse, EnableTrustAnchorErrorBody]:
        """Enables a trust anchor. When enabled, certificates in the trust anchor chain are authorized for trust
        validation. Required permissions: rolesanywhere:EnableTrustAnchor.

        Args:
            trust_anchor_id: The unique identifier of the trust anchor.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api(
                "/trustanchor/{trustAnchorId}/enable"
            ),
            path_params=[param[str]("trustAnchorId", trust_anchor_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[TrustAnchorDetailResponse],
            error_mapper=enable_trust_anchor_error_mapper,
            request_options=request_options,
        )
