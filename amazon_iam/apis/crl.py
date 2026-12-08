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
from ..errors.delete_crl_error import DeleteCrlErrorBody, delete_crl_error_mapper
from ..errors.get_crl_error import GetCrlErrorBody, get_crl_error_mapper
from ..errors.import_crl_error import ImportCrlErrorBody, import_crl_error_mapper
from ..errors.list_crls_error import ListCrlsErrorBody, list_crls_error_mapper
from ..errors.update_crl_error import UpdateCrlErrorBody, update_crl_error_mapper
from ..models.crl_detail_response import CrlDetailResponse
from ..models.crl_request import CrlRequest, CrlRequestDict
from ..models.crls_request import CrlsRequest, CrlsRequestDict
from ..models.list_crls_response import ListCrlsResponse
from ..server.server import Server


class Crl:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CrlWithRawResponse(client, server, auth)

    def delete_crl(self, crl_id: str, *, request_options: RequestOptionsOrDict | None = None) -> CrlDetailResponse:
        """Deletes a certificate revocation list (CRL). Required permissions: rolesanywhere:DeleteCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.delete_crl(crl_id, request_options=request_options))

    def get_crl(self, crl_id: str, *, request_options: RequestOptionsOrDict | None = None) -> CrlDetailResponse:
        """Gets a certificate revocation list (CRL). Required permissions: rolesanywhere:GetCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ServiceUnavailableException ``error`` is ``ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.get_crl(crl_id, request_options=request_options))

    def import_crl(
        self, *, body: CrlsRequest | CrlsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> CrlDetailResponse:
        """Imports the certificate revocation list (CRL). A CRL is a list of certificates that have been revoked by the
        issuing certificate Authority (CA).In order to be properly imported, a CRL must be in PEM format. IAM Roles
        Anywhere validates against the CRL before issuing credentials. Required permissions: rolesanywhere:ImportCrl.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.import_crl(body=body, request_options=request_options))

    def list_crls(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCrlsResponse:
        """Lists all certificate revocation lists (CRL) in the authenticated account and Amazon Web Services Region.
        Required permissions: rolesanywhere:ListCrls.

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
            self._with_raw_response.list_crls(
                next_token=next_token, page_size=page_size, request_options=request_options
            ),
        )

    def update_crl(
        self,
        crl_id: str,
        *,
        body: CrlRequest | CrlRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CrlDetailResponse:
        """Updates the certificate revocation list (CRL). A CRL is a list of certificates that have been revoked by the
        issuing certificate authority (CA). IAM Roles Anywhere validates against the CRL before issuing credentials.
        Required permissions: rolesanywhere:UpdateCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(self._with_raw_response.update_crl(crl_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CrlWithRawResponse:
        return self._with_raw_response


class AsyncCrl:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCrlWithRawResponse(client, server, auth)

    async def delete_crl(
        self, crl_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CrlDetailResponse:
        """Deletes a certificate revocation list (CRL). Required permissions: rolesanywhere:DeleteCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ``error`` is
                ``AccessDeniedException | ResourceNotFoundException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.delete_crl(crl_id, request_options=request_options))

    async def get_crl(
        self, crl_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CrlDetailResponse:
        """Gets a certificate revocation list (CRL). Required permissions: rolesanywhere:GetCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ServiceUnavailableException ``error`` is ``ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.get_crl(crl_id, request_options=request_options))

    async def import_crl(
        self,
        *,
        body: CrlsRequest | CrlsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CrlDetailResponse:
        """Imports the certificate revocation list (CRL). A CRL is a list of certificates that have been revoked by the
        issuing certificate Authority (CA).In order to be properly imported, a CRL must be in PEM format. IAM Roles
        Anywhere validates against the CRL before issuing credentials. Required permissions: rolesanywhere:ImportCrl.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ServiceUnavailableException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.import_crl(body=body, request_options=request_options))

    async def list_crls(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCrlsResponse:
        """Lists all certificate revocation lists (CRL) in the authenticated account and Amazon Web Services Region.
        Required permissions: rolesanywhere:ListCrls.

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
            await self._with_raw_response.list_crls(
                next_token=next_token, page_size=page_size, request_options=request_options
            ),
        )

    async def update_crl(
        self,
        crl_id: str,
        *,
        body: CrlRequest | CrlRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CrlDetailResponse:
        """Updates the certificate revocation list (CRL). A CRL is a list of certificates that have been revoked by the
        issuing certificate authority (CA). IAM Roles Anywhere validates against the CRL before issuing credentials.
        Required permissions: rolesanywhere:UpdateCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ResourceNotFoundException ServiceUnavailableException ValidationException
                ``error`` is ``ValidationException | AccessDeniedException | ResourceNotFoundException |
                ServiceUnavailableException | RawError``."""
        return unwrap(await self._with_raw_response.update_crl(crl_id, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCrlWithRawResponse:
        return self._with_raw_response


class CrlWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_crl(
        self, crl_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CrlDetailResponse, DeleteCrlErrorBody]:
        """Deletes a certificate revocation list (CRL). Required permissions: rolesanywhere:DeleteCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/crl/{crlId}"),
            path_params=[param[str]("crlId", crl_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CrlDetailResponse],
            error_mapper=delete_crl_error_mapper,
            request_options=request_options,
        )

    def get_crl(
        self, crl_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CrlDetailResponse, GetCrlErrorBody]:
        """Gets a certificate revocation list (CRL). Required permissions: rolesanywhere:GetCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/crl/{crlId}"),
            path_params=[param[str]("crlId", crl_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CrlDetailResponse],
            error_mapper=get_crl_error_mapper,
            request_options=request_options,
        )

    def import_crl(
        self, *, body: CrlsRequest | CrlsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CrlDetailResponse, ImportCrlErrorBody]:
        """Imports the certificate revocation list (CRL). A CRL is a list of certificates that have been revoked by the
        issuing certificate Authority (CA).In order to be properly imported, a CRL must be in PEM format. IAM Roles
        Anywhere validates against the CRL before issuing credentials. Required permissions: rolesanywhere:ImportCrl.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/crls"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CrlsRequest | CrlsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CrlDetailResponse],
            error_mapper=import_crl_error_mapper,
            request_options=request_options,
        )

    def list_crls(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCrlsResponse, ListCrlsErrorBody]:
        """Lists all certificate revocation lists (CRL) in the authenticated account and Amazon Web Services Region.
        Required permissions: rolesanywhere:ListCrls.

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
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/crls"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCrlsResponse],
            error_mapper=list_crls_error_mapper,
            request_options=request_options,
        )

    def update_crl(
        self,
        crl_id: str,
        *,
        body: CrlRequest | CrlRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CrlDetailResponse, UpdateCrlErrorBody]:
        """Updates the certificate revocation list (CRL). A CRL is a list of certificates that have been revoked by the
        issuing certificate authority (CA). IAM Roles Anywhere validates against the CRL before issuing credentials.
        Required permissions: rolesanywhere:UpdateCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/crl/{crlId}"),
            path_params=[param[str]("crlId", crl_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CrlRequest | CrlRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CrlDetailResponse],
            error_mapper=update_crl_error_mapper,
            request_options=request_options,
        )


class AsyncCrlWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_crl(
        self, crl_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CrlDetailResponse, DeleteCrlErrorBody]:
        """Deletes a certificate revocation list (CRL). Required permissions: rolesanywhere:DeleteCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/crl/{crlId}"),
            path_params=[param[str]("crlId", crl_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CrlDetailResponse],
            error_mapper=delete_crl_error_mapper,
            request_options=request_options,
        )

    async def get_crl(
        self, crl_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CrlDetailResponse, GetCrlErrorBody]:
        """Gets a certificate revocation list (CRL). Required permissions: rolesanywhere:GetCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/crl/{crlId}"),
            path_params=[param[str]("crlId", crl_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CrlDetailResponse],
            error_mapper=get_crl_error_mapper,
            request_options=request_options,
        )

    async def import_crl(
        self,
        *,
        body: CrlsRequest | CrlsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CrlDetailResponse, ImportCrlErrorBody]:
        """Imports the certificate revocation list (CRL). A CRL is a list of certificates that have been revoked by the
        issuing certificate Authority (CA).In order to be properly imported, a CRL must be in PEM format. IAM Roles
        Anywhere validates against the CRL before issuing credentials. Required permissions: rolesanywhere:ImportCrl.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/crls"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CrlsRequest | CrlsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CrlDetailResponse],
            error_mapper=import_crl_error_mapper,
            request_options=request_options,
        )

    async def list_crls(
        self,
        *,
        next_token: str | None = None,
        page_size: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCrlsResponse, ListCrlsErrorBody]:
        """Lists all certificate revocation lists (CRL) in the authenticated account and Amazon Web Services Region.
        Required permissions: rolesanywhere:ListCrls.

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
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/crls"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("pageSize", page_size)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCrlsResponse],
            error_mapper=list_crls_error_mapper,
            request_options=request_options,
        )

    async def update_crl(
        self,
        crl_id: str,
        *,
        body: CrlRequest | CrlRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CrlDetailResponse, UpdateCrlErrorBody]:
        """Updates the certificate revocation list (CRL). A CRL is a list of certificates that have been revoked by the
        issuing certificate authority (CA). IAM Roles Anywhere validates against the CRL before issuing credentials.
        Required permissions: rolesanywhere:UpdateCrl.

        Args:
            crl_id: The unique identifier of the certificate revocation list (CRL).
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_aws_identity_and_access_management_crl_api("/crl/{crlId}"),
            path_params=[param[str]("crlId", crl_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CrlRequest | CrlRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CrlDetailResponse],
            error_mapper=update_crl_error_mapper,
            request_options=request_options,
        )
