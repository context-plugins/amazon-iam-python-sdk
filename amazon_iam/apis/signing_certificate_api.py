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
    async_empty_response,
    empty_response,
    form_body,
    param,
    unwrap,
)
from ..errors.delete_signing_certificate_error import (
    DeleteSigningCertificateErrorBody,
    delete_signing_certificate_error_mapper,
)
from ..errors.list_signing_certificates_error import (
    ListSigningCertificatesErrorBody,
    list_signing_certificates_error_mapper,
)
from ..errors.update_signing_certificate_error import (
    UpdateSigningCertificateErrorBody,
    update_signing_certificate_error_mapper,
)
from ..models.action_delete_signing_certificate_request import (
    ActionDeleteSigningCertificateRequest,
    ActionDeleteSigningCertificateRequestDict,
)
from ..models.action_list_signing_certificates_request import (
    ActionListSigningCertificatesRequest,
    ActionListSigningCertificatesRequestDict,
)
from ..models.action_update_signing_certificate_request import (
    ActionUpdateSigningCertificateRequest,
    ActionUpdateSigningCertificateRequestDict,
)
from ..server.server import Server


class SigningCertificateApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SigningCertificateApiWithRawResponse(client, server, auth)

    def delete_signing_certificate(
        self,
        body: ActionDeleteSigningCertificateRequest | ActionDeleteSigningCertificateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a signing certificate associated with the specified IAM user. If you do not specify a user name, IAM
        determines the user name implicitly based on the Amazon Web Services access key ID signing the request. This
        operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation
        to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no
        associated IAM users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_signing_certificate(body, request_options=request_options))

    def list_signing_certificates(
        self,
        body: ActionListSigningCertificatesRequest | ActionListSigningCertificatesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the signing certificates associated with the specified IAM user. If none exists,
        the operation returns an empty list. Although each user is limited to a small number of signing certificates,
        you can still paginate the results using the MaxItems and Marker parameters. If the UserName field is not
        specified, the user name is determined implicitly based on the Amazon Web Services access key ID used to sign
        the request for this operation. This operation works for access keys under the Amazon Web Services account.
        Consequently, you can use this operation to manage Amazon Web Services account root user credentials even if the
        Amazon Web Services account has no associated users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_signing_certificates(body, request_options=request_options))

    def update_signing_certificate(
        self,
        body: ActionUpdateSigningCertificateRequest | ActionUpdateSigningCertificateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Changes the status of the specified user signing certificate from active to disabled, or vice versa. This
        operation can be used to disable an IAM user's signing certificate as part of a certificate rotation work flow.
        If the UserName field is not specified, the user name is determined implicitly based on the Amazon Web Services
        access key ID used to sign the request. This operation works for access keys under the Amazon Web Services
        account. Consequently, you can use this operation to manage Amazon Web Services account root user credentials
        even if the Amazon Web Services account has no associated users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_signing_certificate(body, request_options=request_options))

    @property
    def with_raw_response(self) -> SigningCertificateApiWithRawResponse:
        return self._with_raw_response


class AsyncSigningCertificateApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSigningCertificateApiWithRawResponse(client, server, auth)

    async def delete_signing_certificate(
        self,
        body: ActionDeleteSigningCertificateRequest | ActionDeleteSigningCertificateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a signing certificate associated with the specified IAM user. If you do not specify a user name, IAM
        determines the user name implicitly based on the Amazon Web Services access key ID signing the request. This
        operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation
        to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no
        associated IAM users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_signing_certificate(body, request_options=request_options))

    async def list_signing_certificates(
        self,
        body: ActionListSigningCertificatesRequest | ActionListSigningCertificatesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the signing certificates associated with the specified IAM user. If none exists,
        the operation returns an empty list. Although each user is limited to a small number of signing certificates,
        you can still paginate the results using the MaxItems and Marker parameters. If the UserName field is not
        specified, the user name is determined implicitly based on the Amazon Web Services access key ID used to sign
        the request for this operation. This operation works for access keys under the Amazon Web Services account.
        Consequently, you can use this operation to manage Amazon Web Services account root user credentials even if the
        Amazon Web Services account has no associated users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_signing_certificates(body, request_options=request_options))

    async def update_signing_certificate(
        self,
        body: ActionUpdateSigningCertificateRequest | ActionUpdateSigningCertificateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Changes the status of the specified user signing certificate from active to disabled, or vice versa. This
        operation can be used to disable an IAM user's signing certificate as part of a certificate rotation work flow.
        If the UserName field is not specified, the user name is determined implicitly based on the Amazon Web Services
        access key ID used to sign the request. This operation works for access keys under the Amazon Web Services
        account. Consequently, you can use this operation to manage Amazon Web Services account root user credentials
        even if the Amazon Web Services account has no associated users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_signing_certificate(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSigningCertificateApiWithRawResponse:
        return self._with_raw_response


class SigningCertificateApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_signing_certificate(
        self,
        body: ActionDeleteSigningCertificateRequest | ActionDeleteSigningCertificateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSigningCertificateErrorBody]:
        """Deletes a signing certificate associated with the specified IAM user. If you do not specify a user name, IAM
        determines the user name implicitly based on the Amazon Web Services access key ID signing the request. This
        operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation
        to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no
        associated IAM users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSigningCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteSigningCertificateRequest | ActionDeleteSigningCertificateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_signing_certificate_error_mapper,
            request_options=request_options,
        )

    def list_signing_certificates(
        self,
        body: ActionListSigningCertificatesRequest | ActionListSigningCertificatesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSigningCertificatesErrorBody]:
        """Returns information about the signing certificates associated with the specified IAM user. If none exists,
        the operation returns an empty list. Although each user is limited to a small number of signing certificates,
        you can still paginate the results using the MaxItems and Marker parameters. If the UserName field is not
        specified, the user name is determined implicitly based on the Amazon Web Services access key ID used to sign
        the request for this operation. This operation works for access keys under the Amazon Web Services account.
        Consequently, you can use this operation to manage Amazon Web Services account root user credentials even if the
        Amazon Web Services account has no associated users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListSigningCertificates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListSigningCertificatesRequest | ActionListSigningCertificatesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_signing_certificates_error_mapper,
            request_options=request_options,
        )

    def update_signing_certificate(
        self,
        body: ActionUpdateSigningCertificateRequest | ActionUpdateSigningCertificateRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateSigningCertificateErrorBody]:
        """Changes the status of the specified user signing certificate from active to disabled, or vice versa. This
        operation can be used to disable an IAM user's signing certificate as part of a certificate rotation work flow.
        If the UserName field is not specified, the user name is determined implicitly based on the Amazon Web Services
        access key ID used to sign the request. This operation works for access keys under the Amazon Web Services
        account. Consequently, you can use this operation to manage Amazon Web Services account root user credentials
        even if the Amazon Web Services account has no associated users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateSigningCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateSigningCertificateRequest | ActionUpdateSigningCertificateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_signing_certificate_error_mapper,
            request_options=request_options,
        )


class AsyncSigningCertificateApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_signing_certificate(
        self,
        body: ActionDeleteSigningCertificateRequest | ActionDeleteSigningCertificateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSigningCertificateErrorBody]:
        """Deletes a signing certificate associated with the specified IAM user. If you do not specify a user name, IAM
        determines the user name implicitly based on the Amazon Web Services access key ID signing the request. This
        operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation
        to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no
        associated IAM users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSigningCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteSigningCertificateRequest | ActionDeleteSigningCertificateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_signing_certificate_error_mapper,
            request_options=request_options,
        )

    async def list_signing_certificates(
        self,
        body: ActionListSigningCertificatesRequest | ActionListSigningCertificatesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSigningCertificatesErrorBody]:
        """Returns information about the signing certificates associated with the specified IAM user. If none exists,
        the operation returns an empty list. Although each user is limited to a small number of signing certificates,
        you can still paginate the results using the MaxItems and Marker parameters. If the UserName field is not
        specified, the user name is determined implicitly based on the Amazon Web Services access key ID used to sign
        the request for this operation. This operation works for access keys under the Amazon Web Services account.
        Consequently, you can use this operation to manage Amazon Web Services account root user credentials even if the
        Amazon Web Services account has no associated users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListSigningCertificates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListSigningCertificatesRequest | ActionListSigningCertificatesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_signing_certificates_error_mapper,
            request_options=request_options,
        )

    async def update_signing_certificate(
        self,
        body: ActionUpdateSigningCertificateRequest | ActionUpdateSigningCertificateRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateSigningCertificateErrorBody]:
        """Changes the status of the specified user signing certificate from active to disabled, or vice versa. This
        operation can be used to disable an IAM user's signing certificate as part of a certificate rotation work flow.
        If the UserName field is not specified, the user name is determined implicitly based on the Amazon Web Services
        access key ID used to sign the request. This operation works for access keys under the Amazon Web Services
        account. Consequently, you can use this operation to manage Amazon Web Services account root user credentials
        even if the Amazon Web Services account has no associated users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateSigningCertificate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUpdateSigningCertificateRequest | ActionUpdateSigningCertificateRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_signing_certificate_error_mapper,
            request_options=request_options,
        )
