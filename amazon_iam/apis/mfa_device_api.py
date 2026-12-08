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
from ..errors.enable_mfa_device_error import EnableMfaDeviceErrorBody, enable_mfa_device_error_mapper
from ..errors.get_mfa_device_error import GetMfaDeviceErrorBody, get_mfa_device_error_mapper
from ..errors.list_mfa_devices_error import ListMfaDevicesErrorBody, list_mfa_devices_error_mapper
from ..errors.tag_mfa_device_error import TagMfaDeviceErrorBody, tag_mfa_device_error_mapper
from ..errors.untag_mfa_device_error import UntagMfaDeviceErrorBody, untag_mfa_device_error_mapper
from ..models.action_enable_mfa_device_request import ActionEnableMfaDeviceRequest, ActionEnableMfaDeviceRequestDict
from ..models.action_get_mfa_device_request import ActionGetMfaDeviceRequest, ActionGetMfaDeviceRequestDict
from ..models.action_list_mfa_devices_request import ActionListMfaDevicesRequest, ActionListMfaDevicesRequestDict
from ..models.action_tag_mfa_device_request import ActionTagMfaDeviceRequest, ActionTagMfaDeviceRequestDict
from ..models.action_untag_mfa_device_request import ActionUntagMfaDeviceRequest, ActionUntagMfaDeviceRequestDict
from ..server.server import Server


class MfaDeviceApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MfaDeviceApiWithRawResponse(client, server, auth)

    def enable_mfa_device(
        self,
        body: ActionEnableMfaDeviceRequest | ActionEnableMfaDeviceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables the specified MFA device and associates it with the specified IAM user. When enabled, the MFA device
        is required for every subsequent login by the IAM user associated with the device.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException;
                EntityTemporarilyUnmodifiableException; LimitExceededException InvalidAuthenticationCodeException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_mfa_device(body, request_options=request_options))

    def get_mfa_device(
        self,
        body: ActionGetMfaDeviceRequest | ActionGetMfaDeviceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about an MFA device for a specified user.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_mfa_device(body, request_options=request_options))

    def list_mfa_devices(
        self,
        body: ActionListMfaDevicesRequest | ActionListMfaDevicesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the MFA devices for an IAM user. If the request includes a IAM user name, then this operation lists all
        the MFA devices associated with the specified user. If you do not specify a user name, IAM determines the user
        name implicitly based on the Amazon Web Services access key ID signing the request for this operation. You can
        paginate the results using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_mfa_devices(body, request_options=request_options))

    def tag_mfa_device(
        self,
        body: ActionTagMfaDeviceRequest | ActionTagMfaDeviceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more tags to an IAM virtual multi-factor authentication (MFA) device. If a tag with the same key
        name already exists, then that tag is overwritten with the new value. A tag consists of a key name and an
        associated value. By assigning tags to your resources, you can do the following: Administrative grouping and
        discovery - Attach tags to resources to aid in organization and search. For example, you could search for all
        resources with the key name Project and the value MyImportantProject. Or search for all resources with the key
        name Cost Center and the value 41200. Access control - Include tags in IAM user-based and resource-based
        policies. You can use tags to restrict access to only an IAM virtual MFA device that has a specified tag
        attached. For examples of policies that show how to use tags to control access, see Control access using IAM
        tags in the IAM User Guide. If any one of the tags is invalid or if you exceed the allowed maximum number of
        tags, then the entire request fails and the resource is not created. For more information about tagging, see
        Tagging IAM resources in the IAM User Guide. Amazon Web Services always interprets the tag Value as a single
        string. I

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_mfa_device(body, request_options=request_options))

    def untag_mfa_device(
        self,
        body: ActionUntagMfaDeviceRequest | ActionUntagMfaDeviceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified tags from the IAM virtual multi-factor authentication (MFA) device. For more
        information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_mfa_device(body, request_options=request_options))

    @property
    def with_raw_response(self) -> MfaDeviceApiWithRawResponse:
        return self._with_raw_response


class AsyncMfaDeviceApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMfaDeviceApiWithRawResponse(client, server, auth)

    async def enable_mfa_device(
        self,
        body: ActionEnableMfaDeviceRequest | ActionEnableMfaDeviceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables the specified MFA device and associates it with the specified IAM user. When enabled, the MFA device
        is required for every subsequent login by the IAM user associated with the device.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException;
                EntityTemporarilyUnmodifiableException; LimitExceededException InvalidAuthenticationCodeException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.enable_mfa_device(body, request_options=request_options))

    async def get_mfa_device(
        self,
        body: ActionGetMfaDeviceRequest | ActionGetMfaDeviceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about an MFA device for a specified user.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_mfa_device(body, request_options=request_options))

    async def list_mfa_devices(
        self,
        body: ActionListMfaDevicesRequest | ActionListMfaDevicesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the MFA devices for an IAM user. If the request includes a IAM user name, then this operation lists all
        the MFA devices associated with the specified user. If you do not specify a user name, IAM determines the user
        name implicitly based on the Amazon Web Services access key ID signing the request for this operation. You can
        paginate the results using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_mfa_devices(body, request_options=request_options))

    async def tag_mfa_device(
        self,
        body: ActionTagMfaDeviceRequest | ActionTagMfaDeviceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more tags to an IAM virtual multi-factor authentication (MFA) device. If a tag with the same key
        name already exists, then that tag is overwritten with the new value. A tag consists of a key name and an
        associated value. By assigning tags to your resources, you can do the following: Administrative grouping and
        discovery - Attach tags to resources to aid in organization and search. For example, you could search for all
        resources with the key name Project and the value MyImportantProject. Or search for all resources with the key
        name Cost Center and the value 41200. Access control - Include tags in IAM user-based and resource-based
        policies. You can use tags to restrict access to only an IAM virtual MFA device that has a specified tag
        attached. For examples of policies that show how to use tags to control access, see Control access using IAM
        tags in the IAM User Guide. If any one of the tags is invalid or if you exceed the allowed maximum number of
        tags, then the entire request fails and the resource is not created. For more information about tagging, see
        Tagging IAM resources in the IAM User Guide. Amazon Web Services always interprets the tag Value as a single
        string. I

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_mfa_device(body, request_options=request_options))

    async def untag_mfa_device(
        self,
        body: ActionUntagMfaDeviceRequest | ActionUntagMfaDeviceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified tags from the IAM virtual multi-factor authentication (MFA) device. For more
        information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_mfa_device(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMfaDeviceApiWithRawResponse:
        return self._with_raw_response


class MfaDeviceApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def enable_mfa_device(
        self,
        body: ActionEnableMfaDeviceRequest | ActionEnableMfaDeviceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableMfaDeviceErrorBody]:
        """Enables the specified MFA device and associates it with the specified IAM user. When enabled, the MFA device
        is required for every subsequent login by the IAM user associated with the device.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableMFADevice"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionEnableMfaDeviceRequest | ActionEnableMfaDeviceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=enable_mfa_device_error_mapper,
            request_options=request_options,
        )

    def get_mfa_device(
        self,
        body: ActionGetMfaDeviceRequest | ActionGetMfaDeviceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetMfaDeviceErrorBody]:
        """Retrieves information about an MFA device for a specified user.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetMFADevice"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetMfaDeviceRequest | ActionGetMfaDeviceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_mfa_device_error_mapper,
            request_options=request_options,
        )

    def list_mfa_devices(
        self,
        body: ActionListMfaDevicesRequest | ActionListMfaDevicesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListMfaDevicesErrorBody]:
        """Lists the MFA devices for an IAM user. If the request includes a IAM user name, then this operation lists all
        the MFA devices associated with the specified user. If you do not specify a user name, IAM determines the user
        name implicitly based on the Amazon Web Services access key ID signing the request for this operation. You can
        paginate the results using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListMFADevices"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListMfaDevicesRequest | ActionListMfaDevicesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_mfa_devices_error_mapper,
            request_options=request_options,
        )

    def tag_mfa_device(
        self,
        body: ActionTagMfaDeviceRequest | ActionTagMfaDeviceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TagMfaDeviceErrorBody]:
        """Adds one or more tags to an IAM virtual multi-factor authentication (MFA) device. If a tag with the same key
        name already exists, then that tag is overwritten with the new value. A tag consists of a key name and an
        associated value. By assigning tags to your resources, you can do the following: Administrative grouping and
        discovery - Attach tags to resources to aid in organization and search. For example, you could search for all
        resources with the key name Project and the value MyImportantProject. Or search for all resources with the key
        name Cost Center and the value 41200. Access control - Include tags in IAM user-based and resource-based
        policies. You can use tags to restrict access to only an IAM virtual MFA device that has a specified tag
        attached. For examples of policies that show how to use tags to control access, see Control access using IAM
        tags in the IAM User Guide. If any one of the tags is invalid or if you exceed the allowed maximum number of
        tags, then the entire request fails and the resource is not created. For more information about tagging, see
        Tagging IAM resources in the IAM User Guide. Amazon Web Services always interprets the tag Value as a single
        string. I

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TagMFADevice"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTagMfaDeviceRequest | ActionTagMfaDeviceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_mfa_device_error_mapper,
            request_options=request_options,
        )

    def untag_mfa_device(
        self,
        body: ActionUntagMfaDeviceRequest | ActionUntagMfaDeviceRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UntagMfaDeviceErrorBody]:
        """Removes the specified tags from the IAM virtual multi-factor authentication (MFA) device. For more
        information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UntagMFADevice"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUntagMfaDeviceRequest | ActionUntagMfaDeviceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_mfa_device_error_mapper,
            request_options=request_options,
        )


class AsyncMfaDeviceApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def enable_mfa_device(
        self,
        body: ActionEnableMfaDeviceRequest | ActionEnableMfaDeviceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EnableMfaDeviceErrorBody]:
        """Enables the specified MFA device and associates it with the specified IAM user. When enabled, the MFA device
        is required for every subsequent login by the IAM user associated with the device.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableMFADevice"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionEnableMfaDeviceRequest | ActionEnableMfaDeviceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=enable_mfa_device_error_mapper,
            request_options=request_options,
        )

    async def get_mfa_device(
        self,
        body: ActionGetMfaDeviceRequest | ActionGetMfaDeviceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetMfaDeviceErrorBody]:
        """Retrieves information about an MFA device for a specified user.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetMFADevice"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionGetMfaDeviceRequest | ActionGetMfaDeviceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_mfa_device_error_mapper,
            request_options=request_options,
        )

    async def list_mfa_devices(
        self,
        body: ActionListMfaDevicesRequest | ActionListMfaDevicesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListMfaDevicesErrorBody]:
        """Lists the MFA devices for an IAM user. If the request includes a IAM user name, then this operation lists all
        the MFA devices associated with the specified user. If you do not specify a user name, IAM determines the user
        name implicitly based on the Amazon Web Services access key ID signing the request for this operation. You can
        paginate the results using the MaxItems and Marker parameters.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListMFADevices"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionListMfaDevicesRequest | ActionListMfaDevicesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_mfa_devices_error_mapper,
            request_options=request_options,
        )

    async def tag_mfa_device(
        self,
        body: ActionTagMfaDeviceRequest | ActionTagMfaDeviceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TagMfaDeviceErrorBody]:
        """Adds one or more tags to an IAM virtual multi-factor authentication (MFA) device. If a tag with the same key
        name already exists, then that tag is overwritten with the new value. A tag consists of a key name and an
        associated value. By assigning tags to your resources, you can do the following: Administrative grouping and
        discovery - Attach tags to resources to aid in organization and search. For example, you could search for all
        resources with the key name Project and the value MyImportantProject. Or search for all resources with the key
        name Cost Center and the value 41200. Access control - Include tags in IAM user-based and resource-based
        policies. You can use tags to restrict access to only an IAM virtual MFA device that has a specified tag
        attached. For examples of policies that show how to use tags to control access, see Control access using IAM
        tags in the IAM User Guide. If any one of the tags is invalid or if you exceed the allowed maximum number of
        tags, then the entire request fails and the resource is not created. For more information about tagging, see
        Tagging IAM resources in the IAM User Guide. Amazon Web Services always interprets the tag Value as a single
        string. I

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TagMFADevice"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionTagMfaDeviceRequest | ActionTagMfaDeviceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_mfa_device_error_mapper,
            request_options=request_options,
        )

    async def untag_mfa_device(
        self,
        body: ActionUntagMfaDeviceRequest | ActionUntagMfaDeviceRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UntagMfaDeviceErrorBody]:
        """Removes the specified tags from the IAM virtual multi-factor authentication (MFA) device. For more
        information about tagging, see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UntagMFADevice"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionUntagMfaDeviceRequest | ActionUntagMfaDeviceRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_mfa_device_error_mapper,
            request_options=request_options,
        )
