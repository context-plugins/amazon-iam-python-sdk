from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.create_virtual_mfa_device_error import (
    CreateVirtualMfaDeviceErrorBody,
    create_virtual_mfa_device_error_mapper,
)
from ..errors.delete_virtual_mfa_device_error import (
    DeleteVirtualMfaDeviceErrorBody,
    delete_virtual_mfa_device_error_mapper,
)
from ..models.action_create_virtual_mfa_device_request import (
    ActionCreateVirtualMfaDeviceRequest,
    ActionCreateVirtualMfaDeviceRequestDict,
)
from ..models.action_delete_virtual_mfa_device_request import (
    ActionDeleteVirtualMfaDeviceRequest,
    ActionDeleteVirtualMfaDeviceRequestDict,
)
from ..models.action_list_virtual_mfa_devices_request import (
    ActionListVirtualMfaDevicesRequest,
    ActionListVirtualMfaDevicesRequestDict,
)
from ..server.server import Server


class VirtualMfaDeviceApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VirtualMfaDeviceApiWithRawResponse(client, server, auth)

    def create_virtual_mfa_device(
        self,
        body: ActionCreateVirtualMfaDeviceRequest | ActionCreateVirtualMfaDeviceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new virtual MFA device for the Amazon Web Services account. After creating the virtual MFA, use
        EnableMFADevice to attach the MFA device to an IAM user. For more information about creating and working with
        virtual MFA devices, see Using a virtual MFA device in the IAM User Guide. For information about the maximum
        number of MFA devices you can create, see IAM and STS quotas in the IAM User Guide. The seed information
        contained in the QR code and the Base32 string should be treated like any other secret access information. In
        other words, protect the seed information as you would your Amazon Web Services access keys or your passwords.
        After you provision your virtual device, you should ensure that the information is destroyed following secure
        procedures.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException
                InvalidInputException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_virtual_mfa_device(body, request_options=request_options))

    def delete_virtual_mfa_device(
        self,
        body: ActionDeleteVirtualMfaDeviceRequest | ActionDeleteVirtualMfaDeviceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a virtual MFA device. You must deactivate a user's virtual MFA device before you can delete it. For
        information about deactivating MFA devices, see DeactivateMFADevice.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; DeleteConflictException; LimitExceededException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_virtual_mfa_device(body, request_options=request_options))

    def list_virtual_mfa_devices(
        self,
        body: ActionListVirtualMfaDevicesRequest | ActionListVirtualMfaDevicesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the virtual MFA devices defined in the Amazon Web Services account by assignment status. If you do not
        specify an assignment status, the operation returns a list of all virtual MFA devices. Assignment status can be
        Assigned, Unassigned, or Any. IAM resource-listing operations return a subset of the available attributes for
        the resource. For example, this operation does not return tags, even though they are an attribute of the
        returned object. To view tag information for a virtual MFA device, see ListMFADeviceTags. You can paginate the
        results using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_virtual_mfa_devices(body, request_options=request_options))

    @property
    def with_raw_response(self) -> VirtualMfaDeviceApiWithRawResponse:
        return self._with_raw_response


class AsyncVirtualMfaDeviceApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVirtualMfaDeviceApiWithRawResponse(client, server, auth)

    async def create_virtual_mfa_device(
        self,
        body: ActionCreateVirtualMfaDeviceRequest | ActionCreateVirtualMfaDeviceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new virtual MFA device for the Amazon Web Services account. After creating the virtual MFA, use
        EnableMFADevice to attach the MFA device to an IAM user. For more information about creating and working with
        virtual MFA devices, see Using a virtual MFA device in the IAM User Guide. For information about the maximum
        number of MFA devices you can create, see IAM and STS quotas in the IAM User Guide. The seed information
        contained in the QR code and the Base32 string should be treated like any other secret access information. In
        other words, protect the seed information as you would your Amazon Web Services access keys or your passwords.
        After you provision your virtual device, you should ensure that the information is destroyed following secure
        procedures.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException
                InvalidInputException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_virtual_mfa_device(body, request_options=request_options))

    async def delete_virtual_mfa_device(
        self,
        body: ActionDeleteVirtualMfaDeviceRequest | ActionDeleteVirtualMfaDeviceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a virtual MFA device. You must deactivate a user's virtual MFA device before you can delete it. For
        information about deactivating MFA devices, see DeactivateMFADevice.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; DeleteConflictException; LimitExceededException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_virtual_mfa_device(body, request_options=request_options))

    async def list_virtual_mfa_devices(
        self,
        body: ActionListVirtualMfaDevicesRequest | ActionListVirtualMfaDevicesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the virtual MFA devices defined in the Amazon Web Services account by assignment status. If you do not
        specify an assignment status, the operation returns a list of all virtual MFA devices. Assignment status can be
        Assigned, Unassigned, or Any. IAM resource-listing operations return a subset of the available attributes for
        the resource. For example, this operation does not return tags, even though they are an attribute of the
        returned object. To view tag information for a virtual MFA device, see ListMFADeviceTags. You can paginate the
        results using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_virtual_mfa_devices(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncVirtualMfaDeviceApiWithRawResponse:
        return self._with_raw_response


class VirtualMfaDeviceApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_virtual_mfa_device(
        self,
        body: ActionCreateVirtualMfaDeviceRequest | ActionCreateVirtualMfaDeviceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateVirtualMfaDeviceErrorBody]:
        """Creates a new virtual MFA device for the Amazon Web Services account. After creating the virtual MFA, use
        EnableMFADevice to attach the MFA device to an IAM user. For more information about creating and working with
        virtual MFA devices, see Using a virtual MFA device in the IAM User Guide. For information about the maximum
        number of MFA devices you can create, see IAM and STS quotas in the IAM User Guide. The seed information
        contained in the QR code and the Base32 string should be treated like any other secret access information. In
        other words, protect the seed information as you would your Amazon Web Services access keys or your passwords.
        After you provision your virtual device, you should ensure that the information is destroyed following secure
        procedures.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVirtualMFADevice"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateVirtualMfaDeviceRequest | ActionCreateVirtualMfaDeviceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_virtual_mfa_device_error_mapper,
            request_options=request_options,
        )

    def delete_virtual_mfa_device(
        self,
        body: ActionDeleteVirtualMfaDeviceRequest | ActionDeleteVirtualMfaDeviceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteVirtualMfaDeviceErrorBody]:
        """Deletes a virtual MFA device. You must deactivate a user's virtual MFA device before you can delete it. For
        information about deactivating MFA devices, see DeactivateMFADevice.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVirtualMFADevice"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteVirtualMfaDeviceRequest | ActionDeleteVirtualMfaDeviceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_virtual_mfa_device_error_mapper,
            request_options=request_options,
        )

    def list_virtual_mfa_devices(
        self,
        body: ActionListVirtualMfaDevicesRequest | ActionListVirtualMfaDevicesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists the virtual MFA devices defined in the Amazon Web Services account by assignment status. If you do not
        specify an assignment status, the operation returns a list of all virtual MFA devices. Assignment status can be
        Assigned, Unassigned, or Any. IAM resource-listing operations return a subset of the available attributes for
        the resource. For example, this operation does not return tags, even though they are an attribute of the
        returned object. To view tag information for a virtual MFA device, see ListMFADeviceTags. You can paginate the
        results using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListVirtualMFADevices"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListVirtualMfaDevicesRequest | ActionListVirtualMfaDevicesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncVirtualMfaDeviceApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_virtual_mfa_device(
        self,
        body: ActionCreateVirtualMfaDeviceRequest | ActionCreateVirtualMfaDeviceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateVirtualMfaDeviceErrorBody]:
        """Creates a new virtual MFA device for the Amazon Web Services account. After creating the virtual MFA, use
        EnableMFADevice to attach the MFA device to an IAM user. For more information about creating and working with
        virtual MFA devices, see Using a virtual MFA device in the IAM User Guide. For information about the maximum
        number of MFA devices you can create, see IAM and STS quotas in the IAM User Guide. The seed information
        contained in the QR code and the Base32 string should be treated like any other secret access information. In
        other words, protect the seed information as you would your Amazon Web Services access keys or your passwords.
        After you provision your virtual device, you should ensure that the information is destroyed following secure
        procedures.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateVirtualMFADevice"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateVirtualMfaDeviceRequest | ActionCreateVirtualMfaDeviceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_virtual_mfa_device_error_mapper,
            request_options=request_options,
        )

    async def delete_virtual_mfa_device(
        self,
        body: ActionDeleteVirtualMfaDeviceRequest | ActionDeleteVirtualMfaDeviceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteVirtualMfaDeviceErrorBody]:
        """Deletes a virtual MFA device. You must deactivate a user's virtual MFA device before you can delete it. For
        information about deactivating MFA devices, see DeactivateMFADevice.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteVirtualMFADevice"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteVirtualMfaDeviceRequest | ActionDeleteVirtualMfaDeviceRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_virtual_mfa_device_error_mapper,
            request_options=request_options,
        )

    async def list_virtual_mfa_devices(
        self,
        body: ActionListVirtualMfaDevicesRequest | ActionListVirtualMfaDevicesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Lists the virtual MFA devices defined in the Amazon Web Services account by assignment status. If you do not
        specify an assignment status, the operation returns a list of all virtual MFA devices. Assignment status can be
        Assigned, Unassigned, or Any. IAM resource-listing operations return a subset of the available attributes for
        the resource. For example, this operation does not return tags, even though they are an attribute of the
        returned object. To view tag information for a virtual MFA device, see ListMFADeviceTags. You can paginate the
        results using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListVirtualMFADevices"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListVirtualMfaDevicesRequest | ActionListVirtualMfaDevicesRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
