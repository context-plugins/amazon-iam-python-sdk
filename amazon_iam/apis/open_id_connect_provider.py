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
from ..errors.create_open_id_connect_provider_error import (
    CreateOpenIdConnectProviderErrorBody,
    create_open_id_connect_provider_error_mapper,
)
from ..errors.delete_open_id_connect_provider_error import (
    DeleteOpenIdConnectProviderErrorBody,
    delete_open_id_connect_provider_error_mapper,
)
from ..errors.get_open_id_connect_provider_error import (
    GetOpenIdConnectProviderErrorBody,
    get_open_id_connect_provider_error_mapper,
)
from ..errors.list_open_id_connect_providers_error import (
    ListOpenIdConnectProvidersErrorBody,
    list_open_id_connect_providers_error_mapper,
)
from ..errors.tag_open_id_connect_provider_error import (
    TagOpenIdConnectProviderErrorBody,
    tag_open_id_connect_provider_error_mapper,
)
from ..errors.untag_open_id_connect_provider_error import (
    UntagOpenIdConnectProviderErrorBody,
    untag_open_id_connect_provider_error_mapper,
)
from ..models.action_create_open_id_connect_provider_request import (
    ActionCreateOpenIdConnectProviderRequest,
    ActionCreateOpenIdConnectProviderRequestDict,
)
from ..models.action_delete_open_id_connect_provider_request import (
    ActionDeleteOpenIdConnectProviderRequest,
    ActionDeleteOpenIdConnectProviderRequestDict,
)
from ..models.action_get_open_id_connect_provider_request import (
    ActionGetOpenIdConnectProviderRequest,
    ActionGetOpenIdConnectProviderRequestDict,
)
from ..models.action_list_open_id_connect_providers_request import (
    ActionListOpenIdConnectProvidersRequest,
    ActionListOpenIdConnectProvidersRequestDict,
)
from ..models.action_tag_open_id_connect_provider_request import (
    ActionTagOpenIdConnectProviderRequest,
    ActionTagOpenIdConnectProviderRequestDict,
)
from ..models.action_untag_open_id_connect_provider_request import (
    ActionUntagOpenIdConnectProviderRequest,
    ActionUntagOpenIdConnectProviderRequestDict,
)
from ..server.server import Server


class OpenIdConnectProvider:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OpenIdConnectProviderWithRawResponse(client, server, auth)

    def create_open_id_connect_provider(
        self,
        body: ActionCreateOpenIdConnectProviderRequest | ActionCreateOpenIdConnectProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an IAM entity to describe an identity provider (IdP) that supports OpenID Connect (OIDC). The OIDC
        provider that you create with this operation can be used as a principal in a role's trust policy. Such a policy
        establishes a trust relationship between Amazon Web Services and the OIDC provider. If you are using an OIDC
        identity provider from Google, Facebook, or Amazon Cognito, you don't need to create a separate IAM identity
        provider. These OIDC identity providers are already built-in to Amazon Web Services and are available for your
        use. Instead, you can move directly to creating new roles using your identity provider. To learn more, see
        Creating a role for web identity or OpenID connect federation in the IAM User Guide. When you create the IAM
        OIDC provider, you specify the following: The URL of the OIDC identity provider (IdP) to trust A list of client
        IDs (also known as audiences) that identify the application or applications allowed to authenticate using the
        OIDC provider A list of tags that are attached to the specified IAM OIDC provider A list of thumbprints of one
        or more server certificates that the IdP uses You get all of this information from the OIDC IdP you wan

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException
                InvalidInputException; OpenIdIdpCommunicationErrorException ServiceFailureException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_open_id_connect_provider(body, request_options=request_options))

    def delete_open_id_connect_provider(
        self,
        body: ActionDeleteOpenIdConnectProviderRequest | ActionDeleteOpenIdConnectProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an OpenID Connect identity provider (IdP) resource object in IAM. Deleting an IAM OIDC provider
        resource does not update any roles that reference the provider as a principal in their trust policies. Any
        attempt to assume a role that references a deleted provider fails. This operation is idempotent; it does not
        fail or return an error if you call the operation for a provider that does not exist.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_open_id_connect_provider(body, request_options=request_options))

    def get_open_id_connect_provider(
        self,
        body: ActionGetOpenIdConnectProviderRequest | ActionGetOpenIdConnectProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the specified OpenID Connect (OIDC) provider resource object in IAM.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_open_id_connect_provider(body, request_options=request_options))

    def list_open_id_connect_providers(
        self,
        body: ActionListOpenIdConnectProvidersRequest | ActionListOpenIdConnectProvidersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists information about the IAM OpenID Connect (OIDC) provider resource objects defined in the Amazon Web
        Services account. IAM resource-listing operations return a subset of the available attributes for the resource.
        For example, this operation does not return tags, even though they are an attribute of the returned object. To
        view all of the information for an OIDC provider, see GetOpenIDConnectProvider.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_open_id_connect_providers(body, request_options=request_options))

    def tag_open_id_connect_provider(
        self,
        body: ActionTagOpenIdConnectProviderRequest | ActionTagOpenIdConnectProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more tags to an OpenID Connect (OIDC)-compatible identity provider. For more information about
        these providers, see About web identity federation. If a tag with the same key name already exists, then that
        tag is overwritten with the new value. A tag consists of a key name and an associated value. By assigning tags
        to your resources, you can do the following: Administrative grouping and discovery - Attach tags to resources to
        aid in organization and search. For example, you could search for all resources with the key name Project and
        the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200.
        Access control - Include tags in IAM identity-based and resource-based policies. You can use tags to restrict
        access to only an OIDC provider that has a specified tag attached. For examples of policies that show how to use
        tags to control access, see Control access using IAM tags in the IAM User Guide. If any one of the tags is
        invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is
        not created. For more information about tagging, see Tagging IAM resources in the IAM User Guide. A

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_open_id_connect_provider(body, request_options=request_options))

    def untag_open_id_connect_provider(
        self,
        body: ActionUntagOpenIdConnectProviderRequest | ActionUntagOpenIdConnectProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified tags from the specified OpenID Connect (OIDC)-compatible identity provider in IAM. For
        more information about OIDC providers, see About web identity federation. For more information about tagging,
        see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_open_id_connect_provider(body, request_options=request_options))

    @property
    def with_raw_response(self) -> OpenIdConnectProviderWithRawResponse:
        return self._with_raw_response


class AsyncOpenIdConnectProvider:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOpenIdConnectProviderWithRawResponse(client, server, auth)

    async def create_open_id_connect_provider(
        self,
        body: ActionCreateOpenIdConnectProviderRequest | ActionCreateOpenIdConnectProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an IAM entity to describe an identity provider (IdP) that supports OpenID Connect (OIDC). The OIDC
        provider that you create with this operation can be used as a principal in a role's trust policy. Such a policy
        establishes a trust relationship between Amazon Web Services and the OIDC provider. If you are using an OIDC
        identity provider from Google, Facebook, or Amazon Cognito, you don't need to create a separate IAM identity
        provider. These OIDC identity providers are already built-in to Amazon Web Services and are available for your
        use. Instead, you can move directly to creating new roles using your identity provider. To learn more, see
        Creating a role for web identity or OpenID connect federation in the IAM User Guide. When you create the IAM
        OIDC provider, you specify the following: The URL of the OIDC identity provider (IdP) to trust A list of client
        IDs (also known as audiences) that identify the application or applications allowed to authenticate using the
        OIDC provider A list of tags that are attached to the specified IAM OIDC provider A list of thumbprints of one
        or more server certificates that the IdP uses You get all of this information from the OIDC IdP you wan

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; EntityAlreadyExistsException; LimitExceededException
                InvalidInputException; OpenIdIdpCommunicationErrorException ServiceFailureException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_open_id_connect_provider(body, request_options=request_options)
        )

    async def delete_open_id_connect_provider(
        self,
        body: ActionDeleteOpenIdConnectProviderRequest | ActionDeleteOpenIdConnectProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an OpenID Connect identity provider (IdP) resource object in IAM. Deleting an IAM OIDC provider
        resource does not update any roles that reference the provider as a principal in their trust policies. Any
        attempt to assume a role that references a deleted provider fails. This operation is idempotent; it does not
        fail or return an error if you call the operation for a provider that does not exist.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_open_id_connect_provider(body, request_options=request_options)
        )

    async def get_open_id_connect_provider(
        self,
        body: ActionGetOpenIdConnectProviderRequest | ActionGetOpenIdConnectProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the specified OpenID Connect (OIDC) provider resource object in IAM.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidInputException NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_open_id_connect_provider(body, request_options=request_options))

    async def list_open_id_connect_providers(
        self,
        body: ActionListOpenIdConnectProvidersRequest | ActionListOpenIdConnectProvidersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists information about the IAM OpenID Connect (OIDC) provider resource objects defined in the Amazon Web
        Services account. IAM resource-listing operations return a subset of the available attributes for the resource.
        For example, this operation does not return tags, even though they are an attribute of the returned object. To
        view all of the information for an OIDC provider, see GetOpenIDConnectProvider.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_open_id_connect_providers(body, request_options=request_options)
        )

    async def tag_open_id_connect_provider(
        self,
        body: ActionTagOpenIdConnectProviderRequest | ActionTagOpenIdConnectProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds one or more tags to an OpenID Connect (OIDC)-compatible identity provider. For more information about
        these providers, see About web identity federation. If a tag with the same key name already exists, then that
        tag is overwritten with the new value. A tag consists of a key name and an associated value. By assigning tags
        to your resources, you can do the following: Administrative grouping and discovery - Attach tags to resources to
        aid in organization and search. For example, you could search for all resources with the key name Project and
        the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200.
        Access control - Include tags in IAM identity-based and resource-based policies. You can use tags to restrict
        access to only an OIDC provider that has a specified tag attached. For examples of policies that show how to use
        tags to control access, see Control access using IAM tags in the IAM User Guide. If any one of the tags is
        invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is
        not created. For more information about tagging, see Tagging IAM resources in the IAM User Guide. A

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; LimitExceededException InvalidInputException
                NoSuchEntityException ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_open_id_connect_provider(body, request_options=request_options))

    async def untag_open_id_connect_provider(
        self,
        body: ActionUntagOpenIdConnectProviderRequest | ActionUntagOpenIdConnectProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the specified tags from the specified OpenID Connect (OIDC)-compatible identity provider in IAM. For
        more information about OIDC providers, see About web identity federation. For more information about tagging,
        see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException InvalidInputException NoSuchEntityException
                ServiceFailureException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.untag_open_id_connect_provider(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOpenIdConnectProviderWithRawResponse:
        return self._with_raw_response


class OpenIdConnectProviderWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_open_id_connect_provider(
        self,
        body: ActionCreateOpenIdConnectProviderRequest | ActionCreateOpenIdConnectProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateOpenIdConnectProviderErrorBody]:
        """Creates an IAM entity to describe an identity provider (IdP) that supports OpenID Connect (OIDC). The OIDC
        provider that you create with this operation can be used as a principal in a role's trust policy. Such a policy
        establishes a trust relationship between Amazon Web Services and the OIDC provider. If you are using an OIDC
        identity provider from Google, Facebook, or Amazon Cognito, you don't need to create a separate IAM identity
        provider. These OIDC identity providers are already built-in to Amazon Web Services and are available for your
        use. Instead, you can move directly to creating new roles using your identity provider. To learn more, see
        Creating a role for web identity or OpenID connect federation in the IAM User Guide. When you create the IAM
        OIDC provider, you specify the following: The URL of the OIDC identity provider (IdP) to trust A list of client
        IDs (also known as audiences) that identify the application or applications allowed to authenticate using the
        OIDC provider A list of tags that are attached to the specified IAM OIDC provider A list of thumbprints of one
        or more server certificates that the IdP uses You get all of this information from the OIDC IdP you wan

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateOpenIDConnectProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateOpenIdConnectProviderRequest | ActionCreateOpenIdConnectProviderRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_open_id_connect_provider_error_mapper,
            request_options=request_options,
        )

    def delete_open_id_connect_provider(
        self,
        body: ActionDeleteOpenIdConnectProviderRequest | ActionDeleteOpenIdConnectProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteOpenIdConnectProviderErrorBody]:
        """Deletes an OpenID Connect identity provider (IdP) resource object in IAM. Deleting an IAM OIDC provider
        resource does not update any roles that reference the provider as a principal in their trust policies. Any
        attempt to assume a role that references a deleted provider fails. This operation is idempotent; it does not
        fail or return an error if you call the operation for a provider that does not exist.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteOpenIDConnectProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteOpenIdConnectProviderRequest | ActionDeleteOpenIdConnectProviderRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_open_id_connect_provider_error_mapper,
            request_options=request_options,
        )

    def get_open_id_connect_provider(
        self,
        body: ActionGetOpenIdConnectProviderRequest | ActionGetOpenIdConnectProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOpenIdConnectProviderErrorBody]:
        """Returns information about the specified OpenID Connect (OIDC) provider resource object in IAM.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetOpenIDConnectProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetOpenIdConnectProviderRequest | ActionGetOpenIdConnectProviderRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_open_id_connect_provider_error_mapper,
            request_options=request_options,
        )

    def list_open_id_connect_providers(
        self,
        body: ActionListOpenIdConnectProvidersRequest | ActionListOpenIdConnectProvidersRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListOpenIdConnectProvidersErrorBody]:
        """Lists information about the IAM OpenID Connect (OIDC) provider resource objects defined in the Amazon Web
        Services account. IAM resource-listing operations return a subset of the available attributes for the resource.
        For example, this operation does not return tags, even though they are an attribute of the returned object. To
        view all of the information for an OIDC provider, see GetOpenIDConnectProvider.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListOpenIDConnectProviders"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListOpenIdConnectProvidersRequest | ActionListOpenIdConnectProvidersRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_open_id_connect_providers_error_mapper,
            request_options=request_options,
        )

    def tag_open_id_connect_provider(
        self,
        body: ActionTagOpenIdConnectProviderRequest | ActionTagOpenIdConnectProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TagOpenIdConnectProviderErrorBody]:
        """Adds one or more tags to an OpenID Connect (OIDC)-compatible identity provider. For more information about
        these providers, see About web identity federation. If a tag with the same key name already exists, then that
        tag is overwritten with the new value. A tag consists of a key name and an associated value. By assigning tags
        to your resources, you can do the following: Administrative grouping and discovery - Attach tags to resources to
        aid in organization and search. For example, you could search for all resources with the key name Project and
        the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200.
        Access control - Include tags in IAM identity-based and resource-based policies. You can use tags to restrict
        access to only an OIDC provider that has a specified tag attached. For examples of policies that show how to use
        tags to control access, see Control access using IAM tags in the IAM User Guide. If any one of the tags is
        invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is
        not created. For more information about tagging, see Tagging IAM resources in the IAM User Guide. A

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TagOpenIDConnectProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionTagOpenIdConnectProviderRequest | ActionTagOpenIdConnectProviderRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_open_id_connect_provider_error_mapper,
            request_options=request_options,
        )

    def untag_open_id_connect_provider(
        self,
        body: ActionUntagOpenIdConnectProviderRequest | ActionUntagOpenIdConnectProviderRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UntagOpenIdConnectProviderErrorBody]:
        """Removes the specified tags from the specified OpenID Connect (OIDC)-compatible identity provider in IAM. For
        more information about OIDC providers, see About web identity federation. For more information about tagging,
        see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UntagOpenIDConnectProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUntagOpenIdConnectProviderRequest | ActionUntagOpenIdConnectProviderRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_open_id_connect_provider_error_mapper,
            request_options=request_options,
        )


class AsyncOpenIdConnectProviderWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_open_id_connect_provider(
        self,
        body: ActionCreateOpenIdConnectProviderRequest | ActionCreateOpenIdConnectProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateOpenIdConnectProviderErrorBody]:
        """Creates an IAM entity to describe an identity provider (IdP) that supports OpenID Connect (OIDC). The OIDC
        provider that you create with this operation can be used as a principal in a role's trust policy. Such a policy
        establishes a trust relationship between Amazon Web Services and the OIDC provider. If you are using an OIDC
        identity provider from Google, Facebook, or Amazon Cognito, you don't need to create a separate IAM identity
        provider. These OIDC identity providers are already built-in to Amazon Web Services and are available for your
        use. Instead, you can move directly to creating new roles using your identity provider. To learn more, see
        Creating a role for web identity or OpenID connect federation in the IAM User Guide. When you create the IAM
        OIDC provider, you specify the following: The URL of the OIDC identity provider (IdP) to trust A list of client
        IDs (also known as audiences) that identify the application or applications allowed to authenticate using the
        OIDC provider A list of tags that are attached to the specified IAM OIDC provider A list of thumbprints of one
        or more server certificates that the IdP uses You get all of this information from the OIDC IdP you wan

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateOpenIDConnectProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateOpenIdConnectProviderRequest | ActionCreateOpenIdConnectProviderRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_open_id_connect_provider_error_mapper,
            request_options=request_options,
        )

    async def delete_open_id_connect_provider(
        self,
        body: ActionDeleteOpenIdConnectProviderRequest | ActionDeleteOpenIdConnectProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteOpenIdConnectProviderErrorBody]:
        """Deletes an OpenID Connect identity provider (IdP) resource object in IAM. Deleting an IAM OIDC provider
        resource does not update any roles that reference the provider as a principal in their trust policies. Any
        attempt to assume a role that references a deleted provider fails. This operation is idempotent; it does not
        fail or return an error if you call the operation for a provider that does not exist.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteOpenIDConnectProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteOpenIdConnectProviderRequest | ActionDeleteOpenIdConnectProviderRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_open_id_connect_provider_error_mapper,
            request_options=request_options,
        )

    async def get_open_id_connect_provider(
        self,
        body: ActionGetOpenIdConnectProviderRequest | ActionGetOpenIdConnectProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOpenIdConnectProviderErrorBody]:
        """Returns information about the specified OpenID Connect (OIDC) provider resource object in IAM.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetOpenIDConnectProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetOpenIdConnectProviderRequest | ActionGetOpenIdConnectProviderRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_open_id_connect_provider_error_mapper,
            request_options=request_options,
        )

    async def list_open_id_connect_providers(
        self,
        body: ActionListOpenIdConnectProvidersRequest | ActionListOpenIdConnectProvidersRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListOpenIdConnectProvidersErrorBody]:
        """Lists information about the IAM OpenID Connect (OIDC) provider resource objects defined in the Amazon Web
        Services account. IAM resource-listing operations return a subset of the available attributes for the resource.
        For example, this operation does not return tags, even though they are an attribute of the returned object. To
        view all of the information for an OIDC provider, see GetOpenIDConnectProvider.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ListOpenIDConnectProviders"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionListOpenIdConnectProvidersRequest | ActionListOpenIdConnectProvidersRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_open_id_connect_providers_error_mapper,
            request_options=request_options,
        )

    async def tag_open_id_connect_provider(
        self,
        body: ActionTagOpenIdConnectProviderRequest | ActionTagOpenIdConnectProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TagOpenIdConnectProviderErrorBody]:
        """Adds one or more tags to an OpenID Connect (OIDC)-compatible identity provider. For more information about
        these providers, see About web identity federation. If a tag with the same key name already exists, then that
        tag is overwritten with the new value. A tag consists of a key name and an associated value. By assigning tags
        to your resources, you can do the following: Administrative grouping and discovery - Attach tags to resources to
        aid in organization and search. For example, you could search for all resources with the key name Project and
        the value MyImportantProject. Or search for all resources with the key name Cost Center and the value 41200.
        Access control - Include tags in IAM identity-based and resource-based policies. You can use tags to restrict
        access to only an OIDC provider that has a specified tag attached. For examples of policies that show how to use
        tags to control access, see Control access using IAM tags in the IAM User Guide. If any one of the tags is
        invalid or if you exceed the allowed maximum number of tags, then the entire request fails and the resource is
        not created. For more information about tagging, see Tagging IAM resources in the IAM User Guide. A

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=TagOpenIDConnectProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionTagOpenIdConnectProviderRequest | ActionTagOpenIdConnectProviderRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_open_id_connect_provider_error_mapper,
            request_options=request_options,
        )

    async def untag_open_id_connect_provider(
        self,
        body: ActionUntagOpenIdConnectProviderRequest | ActionUntagOpenIdConnectProviderRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UntagOpenIdConnectProviderErrorBody]:
        """Removes the specified tags from the specified OpenID Connect (OIDC)-compatible identity provider in IAM. For
        more information about OIDC providers, see About web identity federation. For more information about tagging,
        see Tagging IAM resources in the IAM User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=UntagOpenIDConnectProvider"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionUntagOpenIdConnectProviderRequest | ActionUntagOpenIdConnectProviderRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_open_id_connect_provider_error_mapper,
            request_options=request_options,
        )
