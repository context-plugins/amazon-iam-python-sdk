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
from ..errors.delete_ssh_public_key_error import DeleteSshPublicKeyErrorBody, delete_ssh_public_key_error_mapper
from ..errors.get_ssh_public_key_error import GetSshPublicKeyErrorBody, get_ssh_public_key_error_mapper
from ..errors.list_ssh_public_keys_error import ListSshPublicKeysErrorBody, list_ssh_public_keys_error_mapper
from ..errors.update_ssh_public_key_error import UpdateSshPublicKeyErrorBody, update_ssh_public_key_error_mapper
from ..models.action_delete_ssh_public_key_request import (
    ActionDeleteSshPublicKeyRequest,
    ActionDeleteSshPublicKeyRequestDict,
)
from ..models.action_get_ssh_public_key_request import ActionGetSshPublicKeyRequest, ActionGetSshPublicKeyRequestDict
from ..models.action_list_ssh_public_keys_request import (
    ActionListSshPublicKeysRequest,
    ActionListSshPublicKeysRequestDict,
)
from ..models.action_update_ssh_public_key_request import (
    ActionUpdateSshPublicKeyRequest,
    ActionUpdateSshPublicKeyRequestDict,
)
from ..server.server import Server


class SshPublicKeyApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SshPublicKeyApiWithRawResponse(client, server, auth)

    def delete_ssh_public_key(
        self,
        body: ActionDeleteSshPublicKeyRequest | ActionDeleteSshPublicKeyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified SSH public key. The SSH public key deleted by this operation is used only for
        authenticating the associated IAM user to an CodeCommit repository. For more information about using SSH keys to
        authenticate to an CodeCommit repository, see Set up CodeCommit for SSH connections in the CodeCommit User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_ssh_public_key(body, request_options=request_options))

    def get_ssh_public_key(
        self,
        body: ActionGetSshPublicKeyRequest | ActionGetSshPublicKeyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the specified SSH public key, including metadata about the key. The SSH public key retrieved by
        this operation is used only for authenticating the associated IAM user to an CodeCommit repository. For more
        information about using SSH keys to authenticate to an CodeCommit repository, see Set up CodeCommit for SSH
        connections in the CodeCommit User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException UnrecognizedPublicKeyEncodingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_ssh_public_key(body, request_options=request_options))

    def list_ssh_public_keys(
        self,
        body: ActionListSshPublicKeysRequest | ActionListSshPublicKeysRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the SSH public keys associated with the specified IAM user. If none exists, the
        operation returns an empty list. The SSH public keys returned by this operation are used only for authenticating
        the IAM user to an CodeCommit repository. For more information about using SSH keys to authenticate to an
        CodeCommit repository, see Set up CodeCommit for SSH connections in the CodeCommit User Guide. Although each
        user is limited to a small number of keys, you can still paginate the results using the MaxItems and Marker
        parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_ssh_public_keys(body, request_options=request_options))

    def update_ssh_public_key(
        self,
        body: ActionUpdateSshPublicKeyRequest | ActionUpdateSshPublicKeyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the status of an IAM user's SSH public key to active or inactive. SSH public keys that are inactive
        cannot be used for authentication. This operation can be used to disable a user's SSH public key as part of a
        key rotation work flow. The SSH public key affected by this operation is used only for authenticating the
        associated IAM user to an CodeCommit repository. For more information about using SSH keys to authenticate to an
        CodeCommit repository, see Set up CodeCommit for SSH connections in the CodeCommit User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_ssh_public_key(body, request_options=request_options))

    @property
    def with_raw_response(self) -> SshPublicKeyApiWithRawResponse:
        return self._with_raw_response


class AsyncSshPublicKeyApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSshPublicKeyApiWithRawResponse(client, server, auth)

    async def delete_ssh_public_key(
        self,
        body: ActionDeleteSshPublicKeyRequest | ActionDeleteSshPublicKeyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified SSH public key. The SSH public key deleted by this operation is used only for
        authenticating the associated IAM user to an CodeCommit repository. For more information about using SSH keys to
        authenticate to an CodeCommit repository, see Set up CodeCommit for SSH connections in the CodeCommit User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_ssh_public_key(body, request_options=request_options))

    async def get_ssh_public_key(
        self,
        body: ActionGetSshPublicKeyRequest | ActionGetSshPublicKeyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the specified SSH public key, including metadata about the key. The SSH public key retrieved by
        this operation is used only for authenticating the associated IAM user to an CodeCommit repository. For more
        information about using SSH keys to authenticate to an CodeCommit repository, see Set up CodeCommit for SSH
        connections in the CodeCommit User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException UnrecognizedPublicKeyEncodingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_ssh_public_key(body, request_options=request_options))

    async def list_ssh_public_keys(
        self,
        body: ActionListSshPublicKeysRequest | ActionListSshPublicKeysRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the SSH public keys associated with the specified IAM user. If none exists, the
        operation returns an empty list. The SSH public keys returned by this operation are used only for authenticating
        the IAM user to an CodeCommit repository. For more information about using SSH keys to authenticate to an
        CodeCommit repository, see Set up CodeCommit for SSH connections in the CodeCommit User Guide. Although each
        user is limited to a small number of keys, you can still paginate the results using the MaxItems and Marker
        parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_ssh_public_keys(body, request_options=request_options))

    async def update_ssh_public_key(
        self,
        body: ActionUpdateSshPublicKeyRequest | ActionUpdateSshPublicKeyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the status of an IAM user's SSH public key to active or inactive. SSH public keys that are inactive
        cannot be used for authentication. This operation can be used to disable a user's SSH public key as part of a
        key rotation work flow. The SSH public key affected by this operation is used only for authenticating the
        associated IAM user to an CodeCommit repository. For more information about using SSH keys to authenticate to an
        CodeCommit repository, see Set up CodeCommit for SSH connections in the CodeCommit User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_ssh_public_key(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSshPublicKeyApiWithRawResponse:
        return self._with_raw_response


class SshPublicKeyApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_ssh_public_key(
        self,
        body: ActionDeleteSshPublicKeyRequest | ActionDeleteSshPublicKeyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSshPublicKeyErrorBody]:
        """Deletes the specified SSH public key. The SSH public key deleted by this operation is used only for
        authenticating the associated IAM user to an CodeCommit repository. For more information about using SSH keys to
        authenticate to an CodeCommit repository, see Set up CodeCommit for SSH connections in the CodeCommit User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSSHPublicKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteSshPublicKeyRequest | ActionDeleteSshPublicKeyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_ssh_public_key_error_mapper,
            request_options=request_options,
        )

    def get_ssh_public_key(
        self,
        body: ActionGetSshPublicKeyRequest | ActionGetSshPublicKeyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSshPublicKeyErrorBody]:
        """Retrieves the specified SSH public key, including metadata about the key. The SSH public key retrieved by
        this operation is used only for authenticating the associated IAM user to an CodeCommit repository. For more
        information about using SSH keys to authenticate to an CodeCommit repository, see Set up CodeCommit for SSH
        connections in the CodeCommit User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetSSHPublicKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetSshPublicKeyRequest | ActionGetSshPublicKeyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_ssh_public_key_error_mapper,
            request_options=request_options,
        )

    def list_ssh_public_keys(
        self,
        body: ActionListSshPublicKeysRequest | ActionListSshPublicKeysRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSshPublicKeysErrorBody]:
        """Returns information about the SSH public keys associated with the specified IAM user. If none exists, the
        operation returns an empty list. The SSH public keys returned by this operation are used only for authenticating
        the IAM user to an CodeCommit repository. For more information about using SSH keys to authenticate to an
        CodeCommit repository, see Set up CodeCommit for SSH connections in the CodeCommit User Guide. Although each
        user is limited to a small number of keys, you can still paginate the results using the MaxItems and Marker
        parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListSSHPublicKeys"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListSshPublicKeysRequest | ActionListSshPublicKeysRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_ssh_public_keys_error_mapper,
            request_options=request_options,
        )

    def update_ssh_public_key(
        self,
        body: ActionUpdateSshPublicKeyRequest | ActionUpdateSshPublicKeyRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateSshPublicKeyErrorBody]:
        """Sets the status of an IAM user's SSH public key to active or inactive. SSH public keys that are inactive
        cannot be used for authentication. This operation can be used to disable a user's SSH public key as part of a
        key rotation work flow. The SSH public key affected by this operation is used only for authenticating the
        associated IAM user to an CodeCommit repository. For more information about using SSH keys to authenticate to an
        CodeCommit repository, see Set up CodeCommit for SSH connections in the CodeCommit User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateSSHPublicKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUpdateSshPublicKeyRequest | ActionUpdateSshPublicKeyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_ssh_public_key_error_mapper,
            request_options=request_options,
        )


class AsyncSshPublicKeyApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_ssh_public_key(
        self,
        body: ActionDeleteSshPublicKeyRequest | ActionDeleteSshPublicKeyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteSshPublicKeyErrorBody]:
        """Deletes the specified SSH public key. The SSH public key deleted by this operation is used only for
        authenticating the associated IAM user to an CodeCommit repository. For more information about using SSH keys to
        authenticate to an CodeCommit repository, see Set up CodeCommit for SSH connections in the CodeCommit User
        Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteSSHPublicKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteSshPublicKeyRequest | ActionDeleteSshPublicKeyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_ssh_public_key_error_mapper,
            request_options=request_options,
        )

    async def get_ssh_public_key(
        self,
        body: ActionGetSshPublicKeyRequest | ActionGetSshPublicKeyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSshPublicKeyErrorBody]:
        """Retrieves the specified SSH public key, including metadata about the key. The SSH public key retrieved by
        this operation is used only for authenticating the associated IAM user to an CodeCommit repository. For more
        information about using SSH keys to authenticate to an CodeCommit repository, see Set up CodeCommit for SSH
        connections in the CodeCommit User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetSSHPublicKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetSshPublicKeyRequest | ActionGetSshPublicKeyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_ssh_public_key_error_mapper,
            request_options=request_options,
        )

    async def list_ssh_public_keys(
        self,
        body: ActionListSshPublicKeysRequest | ActionListSshPublicKeysRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSshPublicKeysErrorBody]:
        """Returns information about the SSH public keys associated with the specified IAM user. If none exists, the
        operation returns an empty list. The SSH public keys returned by this operation are used only for authenticating
        the IAM user to an CodeCommit repository. For more information about using SSH keys to authenticate to an
        CodeCommit repository, see Set up CodeCommit for SSH connections in the CodeCommit User Guide. Although each
        user is limited to a small number of keys, you can still paginate the results using the MaxItems and Marker
        parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListSSHPublicKeys"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListSshPublicKeysRequest | ActionListSshPublicKeysRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_ssh_public_keys_error_mapper,
            request_options=request_options,
        )

    async def update_ssh_public_key(
        self,
        body: ActionUpdateSshPublicKeyRequest | ActionUpdateSshPublicKeyRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateSshPublicKeyErrorBody]:
        """Sets the status of an IAM user's SSH public key to active or inactive. SSH public keys that are inactive
        cannot be used for authentication. This operation can be used to disable a user's SSH public key as part of a
        key rotation work flow. The SSH public key affected by this operation is used only for authenticating the
        associated IAM user to an CodeCommit repository. For more information about using SSH keys to authenticate to an
        CodeCommit repository, see Set up CodeCommit for SSH connections in the CodeCommit User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UpdateSSHPublicKey"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUpdateSshPublicKeyRequest | ActionUpdateSshPublicKeyRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_ssh_public_key_error_mapper,
            request_options=request_options,
        )
