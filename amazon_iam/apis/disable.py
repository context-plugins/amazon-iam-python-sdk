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
from ..errors.disable_crl_error import DisableCrlErrorBody, disable_crl_error_mapper
from ..errors.disable_profile_error import DisableProfileErrorBody, disable_profile_error_mapper
from ..errors.disable_trust_anchor_error import DisableTrustAnchorErrorBody, disable_trust_anchor_error_mapper
from ..models.crl_detail_response import CrlDetailResponse
from ..models.profile_detail_response import ProfileDetailResponse
from ..models.trust_anchor_detail_response import TrustAnchorDetailResponse
from ..server.server import Server


class Disable:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DisableWithRawResponse(client, server, auth)

    def disable_crl(self, crl_id: str, *, request_options: RequestOptionsOrDict | None = None) -> CrlDetailResponse:
        """Disables a certificate revocation list (CRL). Required permissions: rolesanywhere:DisableCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.disable_crl(crl_id, request_options=request_options))

    def disable_profile(
        self, profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ProfileDetailResponse:
        """Disables a profile. When disabled, temporary credential requests with this profile fail. Required
        permissions: rolesanywhere:DisableProfile.

        Args:
            profile_id: The unique identifier of the profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.disable_profile(profile_id, request_options=request_options))

    def disable_trust_anchor(
        self, trust_anchor_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> TrustAnchorDetailResponse:
        """Disables a trust anchor. When disabled, temporary credential requests specifying this trust anchor are
        unauthorized. Required permissions: rolesanywhere:DisableTrustAnchor.

        Args:
            trust_anchor_id: The unique identifier of the trust anchor.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.disable_trust_anchor(trust_anchor_id, request_options=request_options))

    @property
    def with_raw_response(self) -> DisableWithRawResponse:
        return self._with_raw_response


class AsyncDisable:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDisableWithRawResponse(client, server, auth)

    async def disable_crl(
        self, crl_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CrlDetailResponse:
        """Disables a certificate revocation list (CRL). Required permissions: rolesanywhere:DisableCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.disable_crl(crl_id, request_options=request_options))

    async def disable_profile(
        self, profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ProfileDetailResponse:
        """Disables a profile. When disabled, temporary credential requests with this profile fail. Required
        permissions: rolesanywhere:DisableProfile.

        Args:
            profile_id: The unique identifier of the profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.disable_profile(profile_id, request_options=request_options))

    async def disable_trust_anchor(
        self, trust_anchor_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> TrustAnchorDetailResponse:
        """Disables a trust anchor. When disabled, temporary credential requests specifying this trust anchor are
        unauthorized. Required permissions: rolesanywhere:DisableTrustAnchor.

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
            await self._with_raw_response.disable_trust_anchor(trust_anchor_id, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDisableWithRawResponse:
        return self._with_raw_response


class DisableWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def disable_crl(
        self, crl_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CrlDetailResponse, DisableCrlErrorBody]:
        """Disables a certificate revocation list (CRL). Required permissions: rolesanywhere:DisableCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/crl/{crlId}/disable"),
            path_params=[param[str]("crlId", crl_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CrlDetailResponse],
            error_mapper=disable_crl_error_mapper,
            request_options=request_options,
        )

    def disable_profile(
        self, profile_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileDetailResponse, DisableProfileErrorBody]:
        """Disables a profile. When disabled, temporary credential requests with this profile fail. Required
        permissions: rolesanywhere:DisableProfile.

        Args:
            profile_id: The unique identifier of the profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api(
                "/profile/{profileId}/disable"
            ),
            path_params=[param[str]("profileId", profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ProfileDetailResponse],
            error_mapper=disable_profile_error_mapper,
            request_options=request_options,
        )

    def disable_trust_anchor(
        self, trust_anchor_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TrustAnchorDetailResponse, DisableTrustAnchorErrorBody]:
        """Disables a trust anchor. When disabled, temporary credential requests specifying this trust anchor are
        unauthorized. Required permissions: rolesanywhere:DisableTrustAnchor.

        Args:
            trust_anchor_id: The unique identifier of the trust anchor.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api(
                "/trustanchor/{trustAnchorId}/disable"
            ),
            path_params=[param[str]("trustAnchorId", trust_anchor_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[TrustAnchorDetailResponse],
            error_mapper=disable_trust_anchor_error_mapper,
            request_options=request_options,
        )


class AsyncDisableWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def disable_crl(
        self, crl_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CrlDetailResponse, DisableCrlErrorBody]:
        """Disables a certificate revocation list (CRL). Required permissions: rolesanywhere:DisableCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/crl/{crlId}/disable"),
            path_params=[param[str]("crlId", crl_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CrlDetailResponse],
            error_mapper=disable_crl_error_mapper,
            request_options=request_options,
        )

    async def disable_profile(
        self, profile_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ProfileDetailResponse, DisableProfileErrorBody]:
        """Disables a profile. When disabled, temporary credential requests with this profile fail. Required
        permissions: rolesanywhere:DisableProfile.

        Args:
            profile_id: The unique identifier of the profile.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api(
                "/profile/{profileId}/disable"
            ),
            path_params=[param[str]("profileId", profile_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ProfileDetailResponse],
            error_mapper=disable_profile_error_mapper,
            request_options=request_options,
        )

    async def disable_trust_anchor(
        self, trust_anchor_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[TrustAnchorDetailResponse, DisableTrustAnchorErrorBody]:
        """Disables a trust anchor. When disabled, temporary credential requests specifying this trust anchor are
        unauthorized. Required permissions: rolesanywhere:DisableTrustAnchor.

        Args:
            trust_anchor_id: The unique identifier of the trust anchor.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api(
                "/trustanchor/{trustAnchorId}/disable"
            ),
            path_params=[param[str]("trustAnchorId", trust_anchor_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[TrustAnchorDetailResponse],
            error_mapper=disable_trust_anchor_error_mapper,
            request_options=request_options,
        )
