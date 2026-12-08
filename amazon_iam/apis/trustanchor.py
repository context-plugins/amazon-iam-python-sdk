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
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_trust_anchor2_error import CreateTrustAnchor2ErrorBody, create_trust_anchor2_error_mapper
from ..errors.delete_trust_anchor_error import DeleteTrustAnchorErrorBody, delete_trust_anchor_error_mapper
from ..errors.get_trust_anchor_error import GetTrustAnchorErrorBody, get_trust_anchor_error_mapper
from ..errors.list_trust_anchors2_error import ListTrustAnchors2ErrorBody, list_trust_anchors2_error_mapper
from ..errors.update_trust_anchor_error import UpdateTrustAnchorErrorBody, update_trust_anchor_error_mapper
from ..models.list_trust_anchors_response import ListTrustAnchorsResponse
from ..models.trust_anchor_detail_response import TrustAnchorDetailResponse
from ..models.trustanchor_request import TrustanchorRequest, TrustanchorRequestDict
from ..models.trustanchors_request import TrustanchorsRequest, TrustanchorsRequestDict
from ..server.server import Server


class Trustanchor:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TrustanchorWithRawResponse(client, server, auth)

    def create_trust_anchor2(
        self,
        *,
        body: TrustanchorsRequest | TrustanchorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TrustAnchorDetailResponse:
        """Creates a trust anchor to establish trust between IAM Roles Anywhere and your certificate authority (CA). You
        can define a trust anchor as a reference to an Private Certificate Authority (Private CA) or by uploading a CA
        certificate. Your Amazon Web Services workloads can authenticate with the trust anchor using certificates issued
        by the CA in exchange for temporary Amazon Web Services credentials. Required permissions:
        rolesanywhere:CreateTrustAnchor.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.create_trust_anchor2(body=body, request_options=request_options))

    def delete_trust_anchor(
        self, trust_anchor_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> TrustAnchorDetailResponse:
        """Deletes a trust anchor. Required permissions: rolesanywhere:DeleteTrustAnchor.

        Args:
            trust_anchor_id: The unique identifier of the trust anchor.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.delete_trust_anchor(trust_anchor_id, request_options=request_options))

    def get_trust_anchor(
        self, trust_anchor_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> TrustAnchorDetailResponse:
        """Gets a trust anchor. Required permissions: rolesanywhere:GetTrustAnchor.

        Args:
            trust_anchor_id: The unique identifier of the trust anchor.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_trust_anchor(trust_anchor_id, request_options=request_options))

    def list_trust_anchors2(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListTrustAnchorsResponse:
        """Lists the trust anchors in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListTrustAnchors.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.list_trust_anchors2(
                next_token=next_token, page_size=page_size, request_options=request_options
            ),
        )

    def update_trust_anchor(
        self,
        trust_anchor_id: str,
        *,
        body: TrustanchorRequest | TrustanchorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TrustAnchorDetailResponse:
        """Updates a trust anchor. You establish trust between IAM Roles Anywhere and your certificate authority (CA) by
        configuring a trust anchor. You can define a trust anchor as a reference to an Private Certificate Authority
        (Private CA) or by uploading a CA certificate. Your Amazon Web Services workloads can authenticate with the
        trust anchor using certificates issued by the CA in exchange for temporary Amazon Web Services credentials.
        Required permissions: rolesanywhere:UpdateTrustAnchor.

        Args:
            trust_anchor_id: The unique identifier of the trust anchor.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            self._with_raw_response.update_trust_anchor(trust_anchor_id, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> TrustanchorWithRawResponse:
        return self._with_raw_response


class AsyncTrustanchor:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTrustanchorWithRawResponse(client, server, auth)

    async def create_trust_anchor2(
        self,
        *,
        body: TrustanchorsRequest | TrustanchorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TrustAnchorDetailResponse:
        """Creates a trust anchor to establish trust between IAM Roles Anywhere and your certificate authority (CA). You
        can define a trust anchor as a reference to an Private Certificate Authority (Private CA) or by uploading a CA
        certificate. Your Amazon Web Services workloads can authenticate with the trust anchor using certificates issued
        by the CA in exchange for temporary Amazon Web Services credentials. Required permissions:
        rolesanywhere:CreateTrustAnchor.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.create_trust_anchor2(body=body, request_options=request_options))

    async def delete_trust_anchor(
        self, trust_anchor_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> TrustAnchorDetailResponse:
        """Deletes a trust anchor. Required permissions: rolesanywhere:DeleteTrustAnchor.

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
            await self._with_raw_response.delete_trust_anchor(trust_anchor_id, request_options=request_options)
        )

    async def get_trust_anchor(
        self, trust_anchor_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> TrustAnchorDetailResponse:
        """Gets a trust anchor. Required permissions: rolesanywhere:GetTrustAnchor.

        Args:
            trust_anchor_id: The unique identifier of the trust anchor.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.get_trust_anchor(trust_anchor_id, request_options=request_options))

    async def list_trust_anchors2(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListTrustAnchorsResponse:
        """Lists the trust anchors in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListTrustAnchors.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_trust_anchors2(
                next_token=next_token, page_size=page_size, request_options=request_options
            ),
        )

    async def update_trust_anchor(
        self,
        trust_anchor_id: str,
        *,
        body: TrustanchorRequest | TrustanchorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TrustAnchorDetailResponse:
        """Updates a trust anchor. You establish trust between IAM Roles Anywhere and your certificate authority (CA) by
        configuring a trust anchor. You can define a trust anchor as a reference to an Private Certificate Authority
        (Private CA) or by uploading a CA certificate. Your Amazon Web Services workloads can authenticate with the
        trust anchor using certificates issued by the CA in exchange for temporary Amazon Web Services credentials.
        Required permissions: rolesanywhere:UpdateTrustAnchor.

        Args:
            trust_anchor_id: The unique identifier of the trust anchor.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_trust_anchor(
                trust_anchor_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTrustanchorWithRawResponse:
        return self._with_raw_response


class TrustanchorWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_trust_anchor2(
        self,
        *,
        body: TrustanchorsRequest | TrustanchorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustAnchorDetailResponse, CreateTrustAnchor2ErrorBody]:
        """Creates a trust anchor to establish trust between IAM Roles Anywhere and your certificate authority (CA). You
        can define a trust anchor as a reference to an Private Certificate Authority (Private CA) or by uploading a CA
        certificate. Your Amazon Web Services workloads can authenticate with the trust anchor using certificates issued
        by the CA in exchange for temporary Amazon Web Services credentials. Required permissions:
        rolesanywhere:CreateTrustAnchor.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/trustanchors"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrustanchorsRequest | TrustanchorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[TrustAnchorDetailResponse],
            error_mapper=create_trust_anchor2_error_mapper,
            request_options=request_options,
        )

    def delete_trust_anchor(
        self, trust_anchor_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TrustAnchorDetailResponse, DeleteTrustAnchorErrorBody]:
        """Deletes a trust anchor. Required permissions: rolesanywhere:DeleteTrustAnchor.

        Args:
            trust_anchor_id: The unique identifier of the trust anchor.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_aws_identity_and_access_management_crl_api(
                "/trustanchor/{trustAnchorId}"
            ),
            path_params=[param[str]("trustAnchorId", trust_anchor_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[TrustAnchorDetailResponse],
            error_mapper=delete_trust_anchor_error_mapper,
            request_options=request_options,
        )

    def get_trust_anchor(
        self, trust_anchor_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TrustAnchorDetailResponse, GetTrustAnchorErrorBody]:
        """Gets a trust anchor. Required permissions: rolesanywhere:GetTrustAnchor.

        Args:
            trust_anchor_id: The unique identifier of the trust anchor.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api(
                "/trustanchor/{trustAnchorId}"
            ),
            path_params=[param[str]("trustAnchorId", trust_anchor_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[TrustAnchorDetailResponse],
            error_mapper=get_trust_anchor_error_mapper,
            request_options=request_options,
        )

    def list_trust_anchors2(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTrustAnchorsResponse, ListTrustAnchors2ErrorBody]:
        """Lists the trust anchors in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListTrustAnchors.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/trustanchors"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTrustAnchorsResponse],
            error_mapper=list_trust_anchors2_error_mapper,
            request_options=request_options,
        )

    def update_trust_anchor(
        self,
        trust_anchor_id: str,
        *,
        body: TrustanchorRequest | TrustanchorRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustAnchorDetailResponse, UpdateTrustAnchorErrorBody]:
        """Updates a trust anchor. You establish trust between IAM Roles Anywhere and your certificate authority (CA) by
        configuring a trust anchor. You can define a trust anchor as a reference to an Private Certificate Authority
        (Private CA) or by uploading a CA certificate. Your Amazon Web Services workloads can authenticate with the
        trust anchor using certificates issued by the CA in exchange for temporary Amazon Web Services credentials.
        Required permissions: rolesanywhere:UpdateTrustAnchor.

        Args:
            trust_anchor_id: The unique identifier of the trust anchor.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_aws_identity_and_access_management_crl_api(
                "/trustanchor/{trustAnchorId}"
            ),
            path_params=[param[str]("trustAnchorId", trust_anchor_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrustanchorRequest | TrustanchorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[TrustAnchorDetailResponse],
            error_mapper=update_trust_anchor_error_mapper,
            request_options=request_options,
        )


class AsyncTrustanchorWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_trust_anchor2(
        self,
        *,
        body: TrustanchorsRequest | TrustanchorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustAnchorDetailResponse, CreateTrustAnchor2ErrorBody]:
        """Creates a trust anchor to establish trust between IAM Roles Anywhere and your certificate authority (CA). You
        can define a trust anchor as a reference to an Private Certificate Authority (Private CA) or by uploading a CA
        certificate. Your Amazon Web Services workloads can authenticate with the trust anchor using certificates issued
        by the CA in exchange for temporary Amazon Web Services credentials. Required permissions:
        rolesanywhere:CreateTrustAnchor.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/trustanchors"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrustanchorsRequest | TrustanchorsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[TrustAnchorDetailResponse],
            error_mapper=create_trust_anchor2_error_mapper,
            request_options=request_options,
        )

    async def delete_trust_anchor(
        self, trust_anchor_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[TrustAnchorDetailResponse, DeleteTrustAnchorErrorBody]:
        """Deletes a trust anchor. Required permissions: rolesanywhere:DeleteTrustAnchor.

        Args:
            trust_anchor_id: The unique identifier of the trust anchor.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_aws_identity_and_access_management_crl_api(
                "/trustanchor/{trustAnchorId}"
            ),
            path_params=[param[str]("trustAnchorId", trust_anchor_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[TrustAnchorDetailResponse],
            error_mapper=delete_trust_anchor_error_mapper,
            request_options=request_options,
        )

    async def get_trust_anchor(
        self, trust_anchor_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[TrustAnchorDetailResponse, GetTrustAnchorErrorBody]:
        """Gets a trust anchor. Required permissions: rolesanywhere:GetTrustAnchor.

        Args:
            trust_anchor_id: The unique identifier of the trust anchor.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api(
                "/trustanchor/{trustAnchorId}"
            ),
            path_params=[param[str]("trustAnchorId", trust_anchor_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[TrustAnchorDetailResponse],
            error_mapper=get_trust_anchor_error_mapper,
            request_options=request_options,
        )

    async def list_trust_anchors2(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListTrustAnchorsResponse, ListTrustAnchors2ErrorBody]:
        """Lists the trust anchors in the authenticated account and Amazon Web Services Region. Required permissions:
        rolesanywhere:ListTrustAnchors.

        Args:
            next_token: A token that indicates where the output should continue from, if a previous request did not show
                all results. To get the next results, make the request again with this value.
            page_size: The number of resources in the paginated list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/trustanchors"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTrustAnchorsResponse],
            error_mapper=list_trust_anchors2_error_mapper,
            request_options=request_options,
        )

    async def update_trust_anchor(
        self,
        trust_anchor_id: str,
        *,
        body: TrustanchorRequest | TrustanchorRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TrustAnchorDetailResponse, UpdateTrustAnchorErrorBody]:
        """Updates a trust anchor. You establish trust between IAM Roles Anywhere and your certificate authority (CA) by
        configuring a trust anchor. You can define a trust anchor as a reference to an Private Certificate Authority
        (Private CA) or by uploading a CA certificate. Your Amazon Web Services workloads can authenticate with the
        trust anchor using certificates issued by the CA in exchange for temporary Amazon Web Services credentials.
        Required permissions: rolesanywhere:UpdateTrustAnchor.

        Args:
            trust_anchor_id: The unique identifier of the trust anchor.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_aws_identity_and_access_management_crl_api(
                "/trustanchor/{trustAnchorId}"
            ),
            path_params=[param[str]("trustAnchorId", trust_anchor_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TrustanchorRequest | TrustanchorRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[TrustAnchorDetailResponse],
            error_mapper=update_trust_anchor_error_mapper,
            request_options=request_options,
        )
