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
from ..errors.create_access_key_error import CreateAccessKeyErrorBody, create_access_key_error_mapper
from ..errors.delete_access_key_error import DeleteAccessKeyErrorBody, delete_access_key_error_mapper
from ..errors.list_access_keys_error import ListAccessKeysErrorBody, list_access_keys_error_mapper
from ..errors.update_access_key_error import UpdateAccessKeyErrorBody, update_access_key_error_mapper
from ..models.action_create_access_key_request import ActionCreateAccessKeyRequest, ActionCreateAccessKeyRequestDict
from ..models.action_delete_access_key_request import ActionDeleteAccessKeyRequest, ActionDeleteAccessKeyRequestDict
from ..models.action_list_access_keys_request import ActionListAccessKeysRequest, ActionListAccessKeysRequestDict
from ..models.action_update_access_key_request import ActionUpdateAccessKeyRequest, ActionUpdateAccessKeyRequestDict
from ..server.server import Server


class AccessKeys:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AccessKeysWithRawResponse(client, server, auth)

    def create_access_key(
        self,
        body: ActionCreateAccessKeyRequest | ActionCreateAccessKeyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new Amazon Web Services secret access key and corresponding Amazon Web Services access key ID for
        the specified user. The default status for new keys is Active. If you do not specify a user name, IAM determines
        the user name implicitly based on the Amazon Web Services access key ID signing the request. This operation
        works for access keys under the Amazon Web Services account. Consequently, you can use this operation to manage
        Amazon Web Services account root user credentials. This is true even if the Amazon Web Services account has no
        associated users. For information about quotas on the number of keys you can create, see IAM and STS quotas in
        the IAM User Guide. To ensure the security of your Amazon Web Services account, the secret access key is
        accessible only during key and user creation. You must save the key (for example, in a text file) if you want to
        be able to access it again. If a secret key is lost, you can delete the access keys for the associated user and
        then create new keys.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_access_key(body, request_options=request_options))

    def delete_access_key(
        self,
        body: ActionDeleteAccessKeyRequest | ActionDeleteAccessKeyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the access key pair associated with the specified IAM user. If you do not specify a user name, IAM
        determines the user name implicitly based on the Amazon Web Services access key ID signing the request. This
        operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation
        to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no
        associated users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_access_key(body, request_options=request_options))

    def list_access_keys(
        self,
        body: ActionListAccessKeysRequest | ActionListAccessKeysRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the access key IDs associated with the specified IAM user. If there is none, the
        operation returns an empty list. Although each user is limited to a small number of keys, you can still paginate
        the results using the MaxItems and Marker parameters. If the UserName is not specified, the user name is
        determined implicitly based on the Amazon Web Services access key ID used to sign the request. If a temporary
        access key is used, then UserName is required. If a long-term key is assigned to the user, then UserName is not
        required. This operation works for access keys under the Amazon Web Services account. If the Amazon Web Services
        account has no associated users, the root user returns it's own access key IDs by running this command. To
        ensure the security of your Amazon Web Services account, the secret access key is accessible only during key and
        user creation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_access_keys(body, request_options=request_options))

    def update_access_key(
        self,
        body: ActionUpdateAccessKeyRequest | ActionUpdateAccessKeyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Changes the status of the specified access key from Active to Inactive, or vice versa. This operation can be
        used to disable a user's key as part of a key rotation workflow. If the UserName is not specified, the user name
        is determined implicitly based on the Amazon Web Services access key ID used to sign the request. If a temporary
        access key is used, then UserName is required. If a long-term key is assigned to the user, then UserName is not
        required. This operation works for access keys under the Amazon Web Services account. Consequently, you can use
        this operation to manage Amazon Web Services account root user credentials even if the Amazon Web Services
        account has no associated users. For information about rotating keys, see Managing keys and certificates in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_access_key(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AccessKeysWithRawResponse:
        return self._with_raw_response


class AsyncAccessKeys:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAccessKeysWithRawResponse(client, server, auth)

    async def create_access_key(
        self,
        body: ActionCreateAccessKeyRequest | ActionCreateAccessKeyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new Amazon Web Services secret access key and corresponding Amazon Web Services access key ID for
        the specified user. The default status for new keys is Active. If you do not specify a user name, IAM determines
        the user name implicitly based on the Amazon Web Services access key ID signing the request. This operation
        works for access keys under the Amazon Web Services account. Consequently, you can use this operation to manage
        Amazon Web Services account root user credentials. This is true even if the Amazon Web Services account has no
        associated users. For information about quotas on the number of keys you can create, see IAM and STS quotas in
        the IAM User Guide. To ensure the security of your Amazon Web Services account, the secret access key is
        accessible only during key and user creation. You must save the key (for example, in a text file) if you want to
        be able to access it again. If a secret key is lost, you can delete the access keys for the associated user and
        then create new keys.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_access_key(body, request_options=request_options))

    async def delete_access_key(
        self,
        body: ActionDeleteAccessKeyRequest | ActionDeleteAccessKeyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the access key pair associated with the specified IAM user. If you do not specify a user name, IAM
        determines the user name implicitly based on the Amazon Web Services access key ID signing the request. This
        operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation
        to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no
        associated users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: LimitExceededException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_access_key(body, request_options=request_options))

    async def list_access_keys(
        self,
        body: ActionListAccessKeysRequest | ActionListAccessKeysRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the access key IDs associated with the specified IAM user. If there is none, the
        operation returns an empty list. Although each user is limited to a small number of keys, you can still paginate
        the results using the MaxItems and Marker parameters. If the UserName is not specified, the user name is
        determined implicitly based on the Amazon Web Services access key ID used to sign the request. If a temporary
        access key is used, then UserName is required. If a long-term key is assigned to the user, then UserName is not
        required. This operation works for access keys under the Amazon Web Services account. If the Amazon Web Services
        account has no associated users, the root user returns it's own access key IDs by running this command. To
        ensure the security of your Amazon Web Services account, the secret access key is accessible only during key and
        user creation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_access_keys(body, request_options=request_options))

    async def update_access_key(
        self,
        body: ActionUpdateAccessKeyRequest | ActionUpdateAccessKeyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Changes the status of the specified access key from Active to Inactive, or vice versa. This operation can be
        used to disable a user's key as part of a key rotation workflow. If the UserName is not specified, the user name
        is determined implicitly based on the Amazon Web Services access key ID used to sign the request. If a temporary
        access key is used, then UserName is required. If a long-term key is assigned to the user, then UserName is not
        required. This operation works for access keys under the Amazon Web Services account. Consequently, you can use
        this operation to manage Amazon Web Services account root user credentials even if the Amazon Web Services
        account has no associated users. For information about rotating keys, see Managing keys and certificates in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException LimitExceededException NoSuchEntityException ServiceFailureException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_access_key(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAccessKeysWithRawResponse:
        return self._with_raw_response


class AccessKeysWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_access_key(
        self,
        body: ActionCreateAccessKeyRequest | ActionCreateAccessKeyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateAccessKeyErrorBody]:
        """Creates a new Amazon Web Services secret access key and corresponding Amazon Web Services access key ID for
        the specified user. The default status for new keys is Active. If you do not specify a user name, IAM determines
        the user name implicitly based on the Amazon Web Services access key ID signing the request. This operation
        works for access keys under the Amazon Web Services account. Consequently, you can use this operation to manage
        Amazon Web Services account root user credentials. This is true even if the Amazon Web Services account has no
        associated users. For information about quotas on the number of keys you can create, see IAM and STS quotas in
        the IAM User Guide. To ensure the security of your Amazon Web Services account, the secret access key is
        accessible only during key and user creation. You must save the key (for example, in a text file) if you want to
        be able to access it again. If a secret key is lost, you can delete the access keys for the associated user and
        then create new keys.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateAccessKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateAccessKeyRequest | ActionCreateAccessKeyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_access_key_error_mapper,
            request_options=request_options,
        )

    def delete_access_key(
        self,
        body: ActionDeleteAccessKeyRequest | ActionDeleteAccessKeyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAccessKeyErrorBody]:
        """Deletes the access key pair associated with the specified IAM user. If you do not specify a user name, IAM
        determines the user name implicitly based on the Amazon Web Services access key ID signing the request. This
        operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation
        to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no
        associated users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteAccessKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteAccessKeyRequest | ActionDeleteAccessKeyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_access_key_error_mapper,
            request_options=request_options,
        )

    def list_access_keys(
        self,
        body: ActionListAccessKeysRequest | ActionListAccessKeysRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAccessKeysErrorBody]:
        """Returns information about the access key IDs associated with the specified IAM user. If there is none, the
        operation returns an empty list. Although each user is limited to a small number of keys, you can still paginate
        the results using the MaxItems and Marker parameters. If the UserName is not specified, the user name is
        determined implicitly based on the Amazon Web Services access key ID used to sign the request. If a temporary
        access key is used, then UserName is required. If a long-term key is assigned to the user, then UserName is not
        required. This operation works for access keys under the Amazon Web Services account. If the Amazon Web Services
        account has no associated users, the root user returns it's own access key IDs by running this command. To
        ensure the security of your Amazon Web Services account, the secret access key is accessible only during key and
        user creation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListAccessKeys"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListAccessKeysRequest | ActionListAccessKeysRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_access_keys_error_mapper,
            request_options=request_options,
        )

    def update_access_key(
        self,
        body: ActionUpdateAccessKeyRequest | ActionUpdateAccessKeyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAccessKeyErrorBody]:
        """Changes the status of the specified access key from Active to Inactive, or vice versa. This operation can be
        used to disable a user's key as part of a key rotation workflow. If the UserName is not specified, the user name
        is determined implicitly based on the Amazon Web Services access key ID used to sign the request. If a temporary
        access key is used, then UserName is required. If a long-term key is assigned to the user, then UserName is not
        required. This operation works for access keys under the Amazon Web Services account. Consequently, you can use
        this operation to manage Amazon Web Services account root user credentials even if the Amazon Web Services
        account has no associated users. For information about rotating keys, see Managing keys and certificates in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateAccessKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUpdateAccessKeyRequest | ActionUpdateAccessKeyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_access_key_error_mapper,
            request_options=request_options,
        )


class AsyncAccessKeysWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_access_key(
        self,
        body: ActionCreateAccessKeyRequest | ActionCreateAccessKeyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateAccessKeyErrorBody]:
        """Creates a new Amazon Web Services secret access key and corresponding Amazon Web Services access key ID for
        the specified user. The default status for new keys is Active. If you do not specify a user name, IAM determines
        the user name implicitly based on the Amazon Web Services access key ID signing the request. This operation
        works for access keys under the Amazon Web Services account. Consequently, you can use this operation to manage
        Amazon Web Services account root user credentials. This is true even if the Amazon Web Services account has no
        associated users. For information about quotas on the number of keys you can create, see IAM and STS quotas in
        the IAM User Guide. To ensure the security of your Amazon Web Services account, the secret access key is
        accessible only during key and user creation. You must save the key (for example, in a text file) if you want to
        be able to access it again. If a secret key is lost, you can delete the access keys for the associated user and
        then create new keys.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateAccessKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateAccessKeyRequest | ActionCreateAccessKeyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_access_key_error_mapper,
            request_options=request_options,
        )

    async def delete_access_key(
        self,
        body: ActionDeleteAccessKeyRequest | ActionDeleteAccessKeyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAccessKeyErrorBody]:
        """Deletes the access key pair associated with the specified IAM user. If you do not specify a user name, IAM
        determines the user name implicitly based on the Amazon Web Services access key ID signing the request. This
        operation works for access keys under the Amazon Web Services account. Consequently, you can use this operation
        to manage Amazon Web Services account root user credentials even if the Amazon Web Services account has no
        associated users.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteAccessKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteAccessKeyRequest | ActionDeleteAccessKeyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_access_key_error_mapper,
            request_options=request_options,
        )

    async def list_access_keys(
        self,
        body: ActionListAccessKeysRequest | ActionListAccessKeysRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAccessKeysErrorBody]:
        """Returns information about the access key IDs associated with the specified IAM user. If there is none, the
        operation returns an empty list. Although each user is limited to a small number of keys, you can still paginate
        the results using the MaxItems and Marker parameters. If the UserName is not specified, the user name is
        determined implicitly based on the Amazon Web Services access key ID used to sign the request. If a temporary
        access key is used, then UserName is required. If a long-term key is assigned to the user, then UserName is not
        required. This operation works for access keys under the Amazon Web Services account. If the Amazon Web Services
        account has no associated users, the root user returns it's own access key IDs by running this command. To
        ensure the security of your Amazon Web Services account, the secret access key is accessible only during key and
        user creation.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListAccessKeys"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListAccessKeysRequest | ActionListAccessKeysRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_access_keys_error_mapper,
            request_options=request_options,
        )

    async def update_access_key(
        self,
        body: ActionUpdateAccessKeyRequest | ActionUpdateAccessKeyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAccessKeyErrorBody]:
        """Changes the status of the specified access key from Active to Inactive, or vice versa. This operation can be
        used to disable a user's key as part of a key rotation workflow. If the UserName is not specified, the user name
        is determined implicitly based on the Amazon Web Services access key ID used to sign the request. If a temporary
        access key is used, then UserName is required. If a long-term key is assigned to the user, then UserName is not
        required. This operation works for access keys under the Amazon Web Services account. Consequently, you can use
        this operation to manage Amazon Web Services account root user credentials even if the Amazon Web Services
        account has no associated users. For information about rotating keys, see Managing keys and certificates in the
        IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateAccessKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUpdateAccessKeyRequest | ActionUpdateAccessKeyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_access_key_error_mapper,
            request_options=request_options,
        )
