<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_iam/apis/operations.py` · 87 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.acquire_role

- **Route**: `POST /?Action=AcquireRole`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def acquire_role(body: ActionAcquireRoleRequest | ActionAcquireRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AcquireRoleErrorBody]`
- **Error**: `AcquireRoleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAcquireRoleRequest` | `amazon_iam/models/action_acquire_role_request.py` |
| `ActionAcquireRoleRequestDict` | `amazon_iam/models/action_acquire_role_request.py` |
| `AcquireRoleErrorBody` | `amazon_iam/errors/acquire_role_error.py` |

### client.operations.add_client_id_to_open_id_connect_provider

- **Route**: `POST /?Action=AddClientIDToOpenIDConnectProvider`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def add_client_id_to_open_id_connect_provider(body: ActionAddClientIdToOpenIdConnectProviderRequest | ActionAddClientIdToOpenIdConnectProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddClientIdToOpenIdConnectProviderErrorBody]`
- **Error**: `AddClientIdToOpenIdConnectProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAddClientIdToOpenIdConnectProviderRequest` | `amazon_iam/models/action_add_client_id_to_open_id_connect_provider_request.py` |
| `ActionAddClientIdToOpenIdConnectProviderRequestDict` | `amazon_iam/models/action_add_client_id_to_open_id_connect_provider_request.py` |
| `AddClientIdToOpenIdConnectProviderErrorBody` | `amazon_iam/errors/add_client_id_to_open_id_connect_provider_error.py` |

### client.operations.assume_role

- **Route**: `POST /?Action=AssumeRole`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def assume_role(body: ActionAssumeRoleRequest | ActionAssumeRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssumeRoleErrorBody]`
- **Error**: `AssumeRoleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAssumeRoleRequest` | `amazon_iam/models/action_assume_role_request.py` |
| `ActionAssumeRoleRequestDict` | `amazon_iam/models/action_assume_role_request.py` |
| `AssumeRoleErrorBody` | `amazon_iam/errors/assume_role_error.py` |

### client.operations.assume_role_with_saml

- **Route**: `POST /?Action=AssumeRoleWithSAML`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def assume_role_with_saml(body: ActionAssumeRoleWithSamlRequest | ActionAssumeRoleWithSamlRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssumeRoleWithSamlErrorBody]`
- **Error**: `AssumeRoleWithSamlErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAssumeRoleWithSamlRequest` | `amazon_iam/models/action_assume_role_with_saml_request.py` |
| `ActionAssumeRoleWithSamlRequestDict` | `amazon_iam/models/action_assume_role_with_saml_request.py` |
| `AssumeRoleWithSamlErrorBody` | `amazon_iam/errors/assume_role_with_saml_error.py` |

### client.operations.assume_role_with_web_identity

- **Route**: `POST /?Action=AssumeRoleWithWebIdentity`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def assume_role_with_web_identity(body: ActionAssumeRoleWithWebIdentityRequest | ActionAssumeRoleWithWebIdentityRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssumeRoleWithWebIdentityErrorBody]`
- **Error**: `AssumeRoleWithWebIdentityErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAssumeRoleWithWebIdentityRequest` | `amazon_iam/models/action_assume_role_with_web_identity_request.py` |
| `ActionAssumeRoleWithWebIdentityRequestDict` | `amazon_iam/models/action_assume_role_with_web_identity_request.py` |
| `AssumeRoleWithWebIdentityErrorBody` | `amazon_iam/errors/assume_role_with_web_identity_error.py` |

### client.operations.assume_root

- **Route**: `POST /?Action=AssumeRoot`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def assume_root(body: ActionAssumeRootRequest | ActionAssumeRootRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssumeRootErrorBody]`
- **Error**: `AssumeRootErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAssumeRootRequest` | `amazon_iam/models/action_assume_root_request.py` |
| `ActionAssumeRootRequestDict` | `amazon_iam/models/action_assume_root_request.py` |
| `AssumeRootErrorBody` | `amazon_iam/errors/assume_root_error.py` |

### client.operations.change_password

- **Route**: `POST /?Action=ChangePassword`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def change_password(body: ActionChangePasswordRequest | ActionChangePasswordRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ChangePasswordErrorBody]`
- **Error**: `ChangePasswordErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionChangePasswordRequest` | `amazon_iam/models/action_change_password_request.py` |
| `ActionChangePasswordRequestDict` | `amazon_iam/models/action_change_password_request.py` |
| `ChangePasswordErrorBody` | `amazon_iam/errors/change_password_error.py` |

### client.operations.create_account_alias

- **Route**: `POST /?Action=CreateAccountAlias`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_account_alias(body: ActionCreateAccountAliasRequest | ActionCreateAccountAliasRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAccountAliasErrorBody]`
- **Error**: `CreateAccountAliasErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateAccountAliasRequest` | `amazon_iam/models/action_create_account_alias_request.py` |
| `ActionCreateAccountAliasRequestDict` | `amazon_iam/models/action_create_account_alias_request.py` |
| `CreateAccountAliasErrorBody` | `amazon_iam/errors/create_account_alias_error.py` |

### client.operations.create_profile

- **Route**: `POST /profiles`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def create_profile(*, body: ProfilesRequest | ProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ProfileDetailResponse`
- **Returns (raw)**: `ApiResult[ProfileDetailResponse, CreateProfileErrorBody]`
- **Error**: `CreateProfileErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfilesRequest` | `amazon_iam/models/profiles_request.py` |
| `ProfilesRequestDict` | `amazon_iam/models/profiles_request.py` |
| `ProfileDetailResponse` | `amazon_iam/models/profile_detail_response.py` |
| `CreateProfileErrorBody` | `amazon_iam/errors/create_profile_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.operations.create_service_linked_role

- **Route**: `POST /?Action=CreateServiceLinkedRole`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_service_linked_role(body: ActionCreateServiceLinkedRoleRequest | ActionCreateServiceLinkedRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateServiceLinkedRoleErrorBody]`
- **Error**: `CreateServiceLinkedRoleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateServiceLinkedRoleRequest` | `amazon_iam/models/action_create_service_linked_role_request.py` |
| `ActionCreateServiceLinkedRoleRequestDict` | `amazon_iam/models/action_create_service_linked_role_request.py` |
| `CreateServiceLinkedRoleErrorBody` | `amazon_iam/errors/create_service_linked_role_error.py` |

### client.operations.create_trust_anchor

- **Route**: `POST /trustanchors`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def create_trust_anchor(*, body: TrustanchorsRequest | TrustanchorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `TrustAnchorDetailResponse`
- **Returns (raw)**: `ApiResult[TrustAnchorDetailResponse, CreateTrustAnchorErrorBody]`
- **Error**: `CreateTrustAnchorErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TrustanchorsRequest` | `amazon_iam/models/trustanchors_request.py` |
| `TrustanchorsRequestDict` | `amazon_iam/models/trustanchors_request.py` |
| `TrustAnchorDetailResponse` | `amazon_iam/models/trust_anchor_detail_response.py` |
| `CreateTrustAnchorErrorBody` | `amazon_iam/errors/create_trust_anchor_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.operations.deactivate_mfa_device

- **Route**: `POST /?Action=DeactivateMFADevice`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def deactivate_mfa_device(body: ActionDeactivateMfaDeviceRequest | ActionDeactivateMfaDeviceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeactivateMfaDeviceErrorBody]`
- **Error**: `DeactivateMfaDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeactivateMfaDeviceRequest` | `amazon_iam/models/action_deactivate_mfa_device_request.py` |
| `ActionDeactivateMfaDeviceRequestDict` | `amazon_iam/models/action_deactivate_mfa_device_request.py` |
| `DeactivateMfaDeviceErrorBody` | `amazon_iam/errors/deactivate_mfa_device_error.py` |

### client.operations.decode_authorization_message

- **Route**: `POST /?Action=DecodeAuthorizationMessage`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def decode_authorization_message(body: ActionDecodeAuthorizationMessageRequest | ActionDecodeAuthorizationMessageRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DecodeAuthorizationMessageErrorBody]`
- **Error**: `DecodeAuthorizationMessageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDecodeAuthorizationMessageRequest` | `amazon_iam/models/action_decode_authorization_message_request.py` |
| `ActionDecodeAuthorizationMessageRequestDict` | `amazon_iam/models/action_decode_authorization_message_request.py` |
| `DecodeAuthorizationMessageErrorBody` | `amazon_iam/errors/decode_authorization_message_error.py` |

### client.operations.delete_account_alias

- **Route**: `POST /?Action=DeleteAccountAlias`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_account_alias(body: ActionDeleteAccountAliasRequest | ActionDeleteAccountAliasRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAccountAliasErrorBody]`
- **Error**: `DeleteAccountAliasErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteAccountAliasRequest` | `amazon_iam/models/action_delete_account_alias_request.py` |
| `ActionDeleteAccountAliasRequestDict` | `amazon_iam/models/action_delete_account_alias_request.py` |
| `DeleteAccountAliasErrorBody` | `amazon_iam/errors/delete_account_alias_error.py` |

### client.operations.delete_attribute_mapping

- **Route**: `DELETE /profiles/{profileId}/mappings`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def delete_attribute_mapping(profile_id: str, certificate_field: str, *, specifiers: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`, `certificate_field`
- **Params**: `profile_id` — path `profileId` · `certificate_field` — query `certificateField` · `specifiers` — query
- **Returns (parsed)**: `DeleteAttributeMappingResponse`
- **Returns (raw)**: `ApiResult[DeleteAttributeMappingResponse, DeleteAttributeMappingErrorBody]`
- **Error**: `DeleteAttributeMappingErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAttributeMappingResponse` | `amazon_iam/models/delete_attribute_mapping_response.py` |
| `DeleteAttributeMappingErrorBody` | `amazon_iam/errors/delete_attribute_mapping_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.operations.delete_role_permissions_boundary

- **Route**: `POST /?Action=DeleteRolePermissionsBoundary`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_role_permissions_boundary(body: ActionDeleteRolePermissionsBoundaryRequest | ActionDeleteRolePermissionsBoundaryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRolePermissionsBoundaryErrorBody]`
- **Error**: `DeleteRolePermissionsBoundaryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteRolePermissionsBoundaryRequest` | `amazon_iam/models/action_delete_role_permissions_boundary_request.py` |
| `ActionDeleteRolePermissionsBoundaryRequestDict` | `amazon_iam/models/action_delete_role_permissions_boundary_request.py` |
| `DeleteRolePermissionsBoundaryErrorBody` | `amazon_iam/errors/delete_role_permissions_boundary_error.py` |

### client.operations.delete_service_linked_role

- **Route**: `POST /?Action=DeleteServiceLinkedRole`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_service_linked_role(body: ActionDeleteServiceLinkedRoleRequest | ActionDeleteServiceLinkedRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteServiceLinkedRoleErrorBody]`
- **Error**: `DeleteServiceLinkedRoleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteServiceLinkedRoleRequest` | `amazon_iam/models/action_delete_service_linked_role_request.py` |
| `ActionDeleteServiceLinkedRoleRequestDict` | `amazon_iam/models/action_delete_service_linked_role_request.py` |
| `DeleteServiceLinkedRoleErrorBody` | `amazon_iam/errors/delete_service_linked_role_error.py` |

### client.operations.delete_user_permissions_boundary

- **Route**: `POST /?Action=DeleteUserPermissionsBoundary`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_user_permissions_boundary(body: ActionDeleteUserPermissionsBoundaryRequest | ActionDeleteUserPermissionsBoundaryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteUserPermissionsBoundaryErrorBody]`
- **Error**: `DeleteUserPermissionsBoundaryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteUserPermissionsBoundaryRequest` | `amazon_iam/models/action_delete_user_permissions_boundary_request.py` |
| `ActionDeleteUserPermissionsBoundaryRequestDict` | `amazon_iam/models/action_delete_user_permissions_boundary_request.py` |
| `DeleteUserPermissionsBoundaryErrorBody` | `amazon_iam/errors/delete_user_permissions_boundary_error.py` |

### client.operations.disable_organizations_root_credentials_management

- **Route**: `POST /?Action=DisableOrganizationsRootCredentialsManagement`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_organizations_root_credentials_management(body: ActionDisableOrganizationsRootCredentialsManagementRequest | ActionDisableOrganizationsRootCredentialsManagementRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableOrganizationsRootCredentialsManagementErrorBody]`
- **Error**: `DisableOrganizationsRootCredentialsManagementErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDisableOrganizationsRootCredentialsManagementRequest` | `amazon_iam/models/action_disable_organizations_root_credentials_management_request.py` |
| `ActionDisableOrganizationsRootCredentialsManagementRequestDict` | `amazon_iam/models/action_disable_organizations_root_credentials_management_request.py` |
| `DisableOrganizationsRootCredentialsManagementErrorBody` | `amazon_iam/errors/disable_organizations_root_credentials_management_error.py` |

### client.operations.disable_organizations_root_sessions

- **Route**: `POST /?Action=DisableOrganizationsRootSessions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_organizations_root_sessions(body: ActionDisableOrganizationsRootSessionsRequest | ActionDisableOrganizationsRootSessionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableOrganizationsRootSessionsErrorBody]`
- **Error**: `DisableOrganizationsRootSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDisableOrganizationsRootSessionsRequest` | `amazon_iam/models/action_disable_organizations_root_sessions_request.py` |
| `ActionDisableOrganizationsRootSessionsRequestDict` | `amazon_iam/models/action_disable_organizations_root_sessions_request.py` |
| `DisableOrganizationsRootSessionsErrorBody` | `amazon_iam/errors/disable_organizations_root_sessions_error.py` |

### client.operations.disable_outbound_web_identity_federation

- **Route**: `POST /?Action=DisableOutboundWebIdentityFederation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def disable_outbound_web_identity_federation(body: ActionDisableOutboundWebIdentityFederationRequest | ActionDisableOutboundWebIdentityFederationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisableOutboundWebIdentityFederationErrorBody]`
- **Error**: `DisableOutboundWebIdentityFederationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDisableOutboundWebIdentityFederationRequest` | `amazon_iam/models/action_disable_outbound_web_identity_federation_request.py` |
| `ActionDisableOutboundWebIdentityFederationRequestDict` | `amazon_iam/models/action_disable_outbound_web_identity_federation_request.py` |
| `DisableOutboundWebIdentityFederationErrorBody` | `amazon_iam/errors/disable_outbound_web_identity_federation_error.py` |

### client.operations.enable_organizations_root_credentials_management

- **Route**: `POST /?Action=EnableOrganizationsRootCredentialsManagement`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_organizations_root_credentials_management(body: ActionEnableOrganizationsRootCredentialsManagementRequest | ActionEnableOrganizationsRootCredentialsManagementRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableOrganizationsRootCredentialsManagementErrorBody]`
- **Error**: `EnableOrganizationsRootCredentialsManagementErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionEnableOrganizationsRootCredentialsManagementRequest` | `amazon_iam/models/action_enable_organizations_root_credentials_management_request.py` |
| `ActionEnableOrganizationsRootCredentialsManagementRequestDict` | `amazon_iam/models/action_enable_organizations_root_credentials_management_request.py` |
| `EnableOrganizationsRootCredentialsManagementErrorBody` | `amazon_iam/errors/enable_organizations_root_credentials_management_error.py` |

### client.operations.enable_organizations_root_sessions

- **Route**: `POST /?Action=EnableOrganizationsRootSessions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_organizations_root_sessions(body: ActionEnableOrganizationsRootSessionsRequest | ActionEnableOrganizationsRootSessionsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableOrganizationsRootSessionsErrorBody]`
- **Error**: `EnableOrganizationsRootSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionEnableOrganizationsRootSessionsRequest` | `amazon_iam/models/action_enable_organizations_root_sessions_request.py` |
| `ActionEnableOrganizationsRootSessionsRequestDict` | `amazon_iam/models/action_enable_organizations_root_sessions_request.py` |
| `EnableOrganizationsRootSessionsErrorBody` | `amazon_iam/errors/enable_organizations_root_sessions_error.py` |

### client.operations.enable_outbound_web_identity_federation

- **Route**: `POST /?Action=EnableOutboundWebIdentityFederation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def enable_outbound_web_identity_federation(body: ActionEnableOutboundWebIdentityFederationRequest | ActionEnableOutboundWebIdentityFederationRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EnableOutboundWebIdentityFederationErrorBody]`
- **Error**: `EnableOutboundWebIdentityFederationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionEnableOutboundWebIdentityFederationRequest` | `amazon_iam/models/action_enable_outbound_web_identity_federation_request.py` |
| `ActionEnableOutboundWebIdentityFederationRequestDict` | `amazon_iam/models/action_enable_outbound_web_identity_federation_request.py` |
| `EnableOutboundWebIdentityFederationErrorBody` | `amazon_iam/errors/enable_outbound_web_identity_federation_error.py` |

### client.operations.generate_credential_report

- **Route**: `POST /?Action=GenerateCredentialReport`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def generate_credential_report(body: ActionGenerateCredentialReportRequest | ActionGenerateCredentialReportRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GenerateCredentialReportErrorBody]`
- **Error**: `GenerateCredentialReportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGenerateCredentialReportRequest` | `amazon_iam/models/action_generate_credential_report_request.py` |
| `ActionGenerateCredentialReportRequestDict` | `amazon_iam/models/action_generate_credential_report_request.py` |
| `GenerateCredentialReportErrorBody` | `amazon_iam/errors/generate_credential_report_error.py` |

### client.operations.generate_organizations_access_report

- **Route**: `POST /?Action=GenerateOrganizationsAccessReport`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def generate_organizations_access_report(body: ActionGenerateOrganizationsAccessReportRequest | ActionGenerateOrganizationsAccessReportRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GenerateOrganizationsAccessReportErrorBody]`
- **Error**: `GenerateOrganizationsAccessReportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGenerateOrganizationsAccessReportRequest` | `amazon_iam/models/action_generate_organizations_access_report_request.py` |
| `ActionGenerateOrganizationsAccessReportRequestDict` | `amazon_iam/models/action_generate_organizations_access_report_request.py` |
| `GenerateOrganizationsAccessReportErrorBody` | `amazon_iam/errors/generate_organizations_access_report_error.py` |

### client.operations.get_access_key_info

- **Route**: `POST /?Action=GetAccessKeyInfo`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_access_key_info(body: ActionGetAccessKeyInfoRequest | ActionGetAccessKeyInfoRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetAccessKeyInfoRequest` | `amazon_iam/models/action_get_access_key_info_request.py` |
| `ActionGetAccessKeyInfoRequestDict` | `amazon_iam/models/action_get_access_key_info_request.py` |

### client.operations.get_access_key_last_used

- **Route**: `POST /?Action=GetAccessKeyLastUsed`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_access_key_last_used(body: ActionGetAccessKeyLastUsedRequest | ActionGetAccessKeyLastUsedRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetAccessKeyLastUsedRequest` | `amazon_iam/models/action_get_access_key_last_used_request.py` |
| `ActionGetAccessKeyLastUsedRequestDict` | `amazon_iam/models/action_get_access_key_last_used_request.py` |

### client.operations.get_account_authorization_details

- **Route**: `POST /?Action=GetAccountAuthorizationDetails`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_account_authorization_details(body: ActionGetAccountAuthorizationDetailsRequest | ActionGetAccountAuthorizationDetailsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAccountAuthorizationDetailsErrorBody]`
- **Error**: `GetAccountAuthorizationDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetAccountAuthorizationDetailsRequest` | `amazon_iam/models/action_get_account_authorization_details_request.py` |
| `ActionGetAccountAuthorizationDetailsRequestDict` | `amazon_iam/models/action_get_account_authorization_details_request.py` |
| `GetAccountAuthorizationDetailsErrorBody` | `amazon_iam/errors/get_account_authorization_details_error.py` |

### client.operations.get_account_properties

- **Route**: `POST /?Action=GetAccountProperties`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_account_properties(body: ActionGetAccountPropertiesRequest | ActionGetAccountPropertiesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAccountPropertiesErrorBody]`
- **Error**: `GetAccountPropertiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetAccountPropertiesRequest` | `amazon_iam/models/action_get_account_properties_request.py` |
| `ActionGetAccountPropertiesRequestDict` | `amazon_iam/models/action_get_account_properties_request.py` |
| `GetAccountPropertiesErrorBody` | `amazon_iam/errors/get_account_properties_error.py` |

### client.operations.get_account_summary

- **Route**: `POST /?Action=GetAccountSummary`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_account_summary(body: ActionGetAccountSummaryRequest | ActionGetAccountSummaryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAccountSummaryErrorBody]`
- **Error**: `GetAccountSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetAccountSummaryRequest` | `amazon_iam/models/action_get_account_summary_request.py` |
| `ActionGetAccountSummaryRequestDict` | `amazon_iam/models/action_get_account_summary_request.py` |
| `GetAccountSummaryErrorBody` | `amazon_iam/errors/get_account_summary_error.py` |

### client.operations.get_caller_identity

- **Route**: `POST /?Action=GetCallerIdentity`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_caller_identity(body: ActionGetCallerIdentityRequest | ActionGetCallerIdentityRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionGetCallerIdentityRequest` | `amazon_iam/models/action_get_caller_identity_request.py` |
| `ActionGetCallerIdentityRequestDict` | `amazon_iam/models/action_get_caller_identity_request.py` |

### client.operations.get_context_keys_for_custom_policy

- **Route**: `POST /?Action=GetContextKeysForCustomPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_context_keys_for_custom_policy(body: ActionGetContextKeysForCustomPolicyRequest | ActionGetContextKeysForCustomPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetContextKeysForCustomPolicyErrorBody]`
- **Error**: `GetContextKeysForCustomPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetContextKeysForCustomPolicyRequest` | `amazon_iam/models/action_get_context_keys_for_custom_policy_request.py` |
| `ActionGetContextKeysForCustomPolicyRequestDict` | `amazon_iam/models/action_get_context_keys_for_custom_policy_request.py` |
| `GetContextKeysForCustomPolicyErrorBody` | `amazon_iam/errors/get_context_keys_for_custom_policy_error.py` |

### client.operations.get_context_keys_for_principal_policy

- **Route**: `POST /?Action=GetContextKeysForPrincipalPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_context_keys_for_principal_policy(body: ActionGetContextKeysForPrincipalPolicyRequest | ActionGetContextKeysForPrincipalPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetContextKeysForPrincipalPolicyErrorBody]`
- **Error**: `GetContextKeysForPrincipalPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetContextKeysForPrincipalPolicyRequest` | `amazon_iam/models/action_get_context_keys_for_principal_policy_request.py` |
| `ActionGetContextKeysForPrincipalPolicyRequestDict` | `amazon_iam/models/action_get_context_keys_for_principal_policy_request.py` |
| `GetContextKeysForPrincipalPolicyErrorBody` | `amazon_iam/errors/get_context_keys_for_principal_policy_error.py` |

### client.operations.get_credential_report

- **Route**: `POST /?Action=GetCredentialReport`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_credential_report(body: ActionGetCredentialReportRequest | ActionGetCredentialReportRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCredentialReportErrorBody]`
- **Error**: `GetCredentialReportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 410, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetCredentialReportRequest` | `amazon_iam/models/action_get_credential_report_request.py` |
| `ActionGetCredentialReportRequestDict` | `amazon_iam/models/action_get_credential_report_request.py` |
| `GetCredentialReportErrorBody` | `amazon_iam/errors/get_credential_report_error.py` |

### client.operations.get_delegated_access_token

- **Route**: `POST /?Action=GetDelegatedAccessToken`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_delegated_access_token(body: ActionGetDelegatedAccessTokenRequest | ActionGetDelegatedAccessTokenRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDelegatedAccessTokenErrorBody]`
- **Error**: `GetDelegatedAccessTokenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetDelegatedAccessTokenRequest` | `amazon_iam/models/action_get_delegated_access_token_request.py` |
| `ActionGetDelegatedAccessTokenRequestDict` | `amazon_iam/models/action_get_delegated_access_token_request.py` |
| `GetDelegatedAccessTokenErrorBody` | `amazon_iam/errors/get_delegated_access_token_error.py` |

### client.operations.get_federation_token

- **Route**: `POST /?Action=GetFederationToken`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_federation_token(body: ActionGetFederationTokenRequest | ActionGetFederationTokenRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetFederationTokenErrorBody]`
- **Error**: `GetFederationTokenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetFederationTokenRequest` | `amazon_iam/models/action_get_federation_token_request.py` |
| `ActionGetFederationTokenRequestDict` | `amazon_iam/models/action_get_federation_token_request.py` |
| `GetFederationTokenErrorBody` | `amazon_iam/errors/get_federation_token_error.py` |

### client.operations.get_human_readable_summary

- **Route**: `POST /?Action=GetHumanReadableSummary`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_human_readable_summary(body: ActionGetHumanReadableSummaryRequest | ActionGetHumanReadableSummaryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetHumanReadableSummaryErrorBody]`
- **Error**: `GetHumanReadableSummaryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetHumanReadableSummaryRequest` | `amazon_iam/models/action_get_human_readable_summary_request.py` |
| `ActionGetHumanReadableSummaryRequestDict` | `amazon_iam/models/action_get_human_readable_summary_request.py` |
| `GetHumanReadableSummaryErrorBody` | `amazon_iam/errors/get_human_readable_summary_error.py` |

### client.operations.get_organizations_access_report

- **Route**: `POST /?Action=GetOrganizationsAccessReport`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_organizations_access_report(body: ActionGetOrganizationsAccessReportRequest | ActionGetOrganizationsAccessReportRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetOrganizationsAccessReportErrorBody]`
- **Error**: `GetOrganizationsAccessReportErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetOrganizationsAccessReportRequest` | `amazon_iam/models/action_get_organizations_access_report_request.py` |
| `ActionGetOrganizationsAccessReportRequestDict` | `amazon_iam/models/action_get_organizations_access_report_request.py` |
| `GetOrganizationsAccessReportErrorBody` | `amazon_iam/errors/get_organizations_access_report_error.py` |

### client.operations.get_outbound_web_identity_federation_info

- **Route**: `POST /?Action=GetOutboundWebIdentityFederationInfo`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_outbound_web_identity_federation_info(body: ActionGetOutboundWebIdentityFederationInfoRequest | ActionGetOutboundWebIdentityFederationInfoRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetOutboundWebIdentityFederationInfoErrorBody]`
- **Error**: `GetOutboundWebIdentityFederationInfoErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetOutboundWebIdentityFederationInfoRequest` | `amazon_iam/models/action_get_outbound_web_identity_federation_info_request.py` |
| `ActionGetOutboundWebIdentityFederationInfoRequestDict` | `amazon_iam/models/action_get_outbound_web_identity_federation_info_request.py` |
| `GetOutboundWebIdentityFederationInfoErrorBody` | `amazon_iam/errors/get_outbound_web_identity_federation_info_error.py` |

### client.operations.get_role_template_version

- **Route**: `POST /?Action=GetRoleTemplateVersion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_role_template_version(body: ActionGetRoleTemplateVersionRequest | ActionGetRoleTemplateVersionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRoleTemplateVersionErrorBody]`
- **Error**: `GetRoleTemplateVersionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetRoleTemplateVersionRequest` | `amazon_iam/models/action_get_role_template_version_request.py` |
| `ActionGetRoleTemplateVersionRequestDict` | `amazon_iam/models/action_get_role_template_version_request.py` |
| `GetRoleTemplateVersionErrorBody` | `amazon_iam/errors/get_role_template_version_error.py` |

### client.operations.get_service_linked_role_deletion_status

- **Route**: `POST /?Action=GetServiceLinkedRoleDeletionStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_service_linked_role_deletion_status(body: ActionGetServiceLinkedRoleDeletionStatusRequest | ActionGetServiceLinkedRoleDeletionStatusRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetServiceLinkedRoleDeletionStatusErrorBody]`
- **Error**: `GetServiceLinkedRoleDeletionStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetServiceLinkedRoleDeletionStatusRequest` | `amazon_iam/models/action_get_service_linked_role_deletion_status_request.py` |
| `ActionGetServiceLinkedRoleDeletionStatusRequestDict` | `amazon_iam/models/action_get_service_linked_role_deletion_status_request.py` |
| `GetServiceLinkedRoleDeletionStatusErrorBody` | `amazon_iam/errors/get_service_linked_role_deletion_status_error.py` |

### client.operations.get_session_token

- **Route**: `POST /?Action=GetSessionToken`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_session_token(body: ActionGetSessionTokenRequest | ActionGetSessionTokenRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSessionTokenErrorBody]`
- **Error**: `GetSessionTokenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [403, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetSessionTokenRequest` | `amazon_iam/models/action_get_session_token_request.py` |
| `ActionGetSessionTokenRequestDict` | `amazon_iam/models/action_get_session_token_request.py` |
| `GetSessionTokenErrorBody` | `amazon_iam/errors/get_session_token_error.py` |

### client.operations.get_subject

- **Route**: `GET /subject/{subjectId}`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def get_subject(subject_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `subject_id`
- **Params**: `subject_id` — path `subjectId`
- **Returns (parsed)**: `SubjectDetailResponse`
- **Returns (raw)**: `ApiResult[SubjectDetailResponse, GetSubjectErrorBody]`
- **Error**: `GetSubjectErrorBody` — **Case A (typed)**
- **Error arms**: `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubjectDetailResponse` | `amazon_iam/models/subject_detail_response.py` |
| `GetSubjectErrorBody` | `amazon_iam/errors/get_subject_error.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.operations.get_web_identity_token

- **Route**: `POST /?Action=GetWebIdentityToken`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_web_identity_token(body: ActionGetWebIdentityTokenRequest | ActionGetWebIdentityTokenRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetWebIdentityTokenErrorBody]`
- **Error**: `GetWebIdentityTokenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetWebIdentityTokenRequest` | `amazon_iam/models/action_get_web_identity_token_request.py` |
| `ActionGetWebIdentityTokenRequestDict` | `amazon_iam/models/action_get_web_identity_token_request.py` |
| `GetWebIdentityTokenErrorBody` | `amazon_iam/errors/get_web_identity_token_error.py` |

### client.operations.import_crl2

- **Route**: `POST /crls`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def import_crl2(*, body: CrlsRequest | CrlsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CrlDetailResponse`
- **Returns (raw)**: `ApiResult[CrlDetailResponse, ImportCrl2ErrorBody]`
- **Error**: `ImportCrl2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CrlsRequest` | `amazon_iam/models/crls_request.py` |
| `CrlsRequestDict` | `amazon_iam/models/crls_request.py` |
| `CrlDetailResponse` | `amazon_iam/models/crl_detail_response.py` |
| `ImportCrl2ErrorBody` | `amazon_iam/errors/import_crl2_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.operations.list_account_aliases

- **Route**: `POST /?Action=ListAccountAliases`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_account_aliases(body: ActionListAccountAliasesRequest | ActionListAccountAliasesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAccountAliasesErrorBody]`
- **Error**: `ListAccountAliasesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListAccountAliasesRequest` | `amazon_iam/models/action_list_account_aliases_request.py` |
| `ActionListAccountAliasesRequestDict` | `amazon_iam/models/action_list_account_aliases_request.py` |
| `ListAccountAliasesErrorBody` | `amazon_iam/errors/list_account_aliases_error.py` |

### client.operations.list_attached_group_policies

- **Route**: `POST /?Action=ListAttachedGroupPolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_attached_group_policies(body: ActionListAttachedGroupPoliciesRequest | ActionListAttachedGroupPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAttachedGroupPoliciesErrorBody]`
- **Error**: `ListAttachedGroupPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListAttachedGroupPoliciesRequest` | `amazon_iam/models/action_list_attached_group_policies_request.py` |
| `ActionListAttachedGroupPoliciesRequestDict` | `amazon_iam/models/action_list_attached_group_policies_request.py` |
| `ListAttachedGroupPoliciesErrorBody` | `amazon_iam/errors/list_attached_group_policies_error.py` |

### client.operations.list_attached_role_policies

- **Route**: `POST /?Action=ListAttachedRolePolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_attached_role_policies(body: ActionListAttachedRolePoliciesRequest | ActionListAttachedRolePoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAttachedRolePoliciesErrorBody]`
- **Error**: `ListAttachedRolePoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListAttachedRolePoliciesRequest` | `amazon_iam/models/action_list_attached_role_policies_request.py` |
| `ActionListAttachedRolePoliciesRequestDict` | `amazon_iam/models/action_list_attached_role_policies_request.py` |
| `ListAttachedRolePoliciesErrorBody` | `amazon_iam/errors/list_attached_role_policies_error.py` |

### client.operations.list_attached_user_policies

- **Route**: `POST /?Action=ListAttachedUserPolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_attached_user_policies(body: ActionListAttachedUserPoliciesRequest | ActionListAttachedUserPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAttachedUserPoliciesErrorBody]`
- **Error**: `ListAttachedUserPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListAttachedUserPoliciesRequest` | `amazon_iam/models/action_list_attached_user_policies_request.py` |
| `ActionListAttachedUserPoliciesRequestDict` | `amazon_iam/models/action_list_attached_user_policies_request.py` |
| `ListAttachedUserPoliciesErrorBody` | `amazon_iam/errors/list_attached_user_policies_error.py` |

### client.operations.list_crls2

- **Route**: `GET /crls`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def list_crls2(*, next_token: str | None = None, page_size: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `page_size` — query `pageSize`
- **Returns (parsed)**: `ListCrlsResponse`
- **Returns (raw)**: `ApiResult[ListCrlsResponse, ListCrls2ErrorBody]`
- **Error**: `ListCrls2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCrlsResponse` | `amazon_iam/models/list_crls_response.py` |
| `ListCrls2ErrorBody` | `amazon_iam/errors/list_crls2_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.operations.list_entities_for_policy

- **Route**: `POST /?Action=ListEntitiesForPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_entities_for_policy(body: ActionListEntitiesForPolicyRequest | ActionListEntitiesForPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListEntitiesForPolicyErrorBody]`
- **Error**: `ListEntitiesForPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListEntitiesForPolicyRequest` | `amazon_iam/models/action_list_entities_for_policy_request.py` |
| `ActionListEntitiesForPolicyRequestDict` | `amazon_iam/models/action_list_entities_for_policy_request.py` |
| `ListEntitiesForPolicyErrorBody` | `amazon_iam/errors/list_entities_for_policy_error.py` |

### client.operations.list_instance_profile_tags

- **Route**: `POST /?Action=ListInstanceProfileTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_instance_profile_tags(body: ActionListInstanceProfileTagsRequest | ActionListInstanceProfileTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListInstanceProfileTagsErrorBody]`
- **Error**: `ListInstanceProfileTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListInstanceProfileTagsRequest` | `amazon_iam/models/action_list_instance_profile_tags_request.py` |
| `ActionListInstanceProfileTagsRequestDict` | `amazon_iam/models/action_list_instance_profile_tags_request.py` |
| `ListInstanceProfileTagsErrorBody` | `amazon_iam/errors/list_instance_profile_tags_error.py` |

### client.operations.list_mfa_device_tags

- **Route**: `POST /?Action=ListMFADeviceTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_mfa_device_tags(body: ActionListMfaDeviceTagsRequest | ActionListMfaDeviceTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListMfaDeviceTagsErrorBody]`
- **Error**: `ListMfaDeviceTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListMfaDeviceTagsRequest` | `amazon_iam/models/action_list_mfa_device_tags_request.py` |
| `ActionListMfaDeviceTagsRequestDict` | `amazon_iam/models/action_list_mfa_device_tags_request.py` |
| `ListMfaDeviceTagsErrorBody` | `amazon_iam/errors/list_mfa_device_tags_error.py` |

### client.operations.list_open_id_connect_provider_tags

- **Route**: `POST /?Action=ListOpenIDConnectProviderTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_open_id_connect_provider_tags(body: ActionListOpenIdConnectProviderTagsRequest | ActionListOpenIdConnectProviderTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListOpenIdConnectProviderTagsErrorBody]`
- **Error**: `ListOpenIdConnectProviderTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListOpenIdConnectProviderTagsRequest` | `amazon_iam/models/action_list_open_id_connect_provider_tags_request.py` |
| `ActionListOpenIdConnectProviderTagsRequestDict` | `amazon_iam/models/action_list_open_id_connect_provider_tags_request.py` |
| `ListOpenIdConnectProviderTagsErrorBody` | `amazon_iam/errors/list_open_id_connect_provider_tags_error.py` |

### client.operations.list_organizations_features

- **Route**: `POST /?Action=ListOrganizationsFeatures`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_organizations_features(body: ActionListOrganizationsFeaturesRequest | ActionListOrganizationsFeaturesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListOrganizationsFeaturesErrorBody]`
- **Error**: `ListOrganizationsFeaturesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListOrganizationsFeaturesRequest` | `amazon_iam/models/action_list_organizations_features_request.py` |
| `ActionListOrganizationsFeaturesRequestDict` | `amazon_iam/models/action_list_organizations_features_request.py` |
| `ListOrganizationsFeaturesErrorBody` | `amazon_iam/errors/list_organizations_features_error.py` |

### client.operations.list_policies_granting_service_access

- **Route**: `POST /?Action=ListPoliciesGrantingServiceAccess`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_policies_granting_service_access(body: ActionListPoliciesGrantingServiceAccessRequest | ActionListPoliciesGrantingServiceAccessRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPoliciesGrantingServiceAccessErrorBody]`
- **Error**: `ListPoliciesGrantingServiceAccessErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListPoliciesGrantingServiceAccessRequest` | `amazon_iam/models/action_list_policies_granting_service_access_request.py` |
| `ActionListPoliciesGrantingServiceAccessRequestDict` | `amazon_iam/models/action_list_policies_granting_service_access_request.py` |
| `ListPoliciesGrantingServiceAccessErrorBody` | `amazon_iam/errors/list_policies_granting_service_access_error.py` |

### client.operations.list_policy_tags

- **Route**: `POST /?Action=ListPolicyTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_policy_tags(body: ActionListPolicyTagsRequest | ActionListPolicyTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPolicyTagsErrorBody]`
- **Error**: `ListPolicyTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListPolicyTagsRequest` | `amazon_iam/models/action_list_policy_tags_request.py` |
| `ActionListPolicyTagsRequestDict` | `amazon_iam/models/action_list_policy_tags_request.py` |
| `ListPolicyTagsErrorBody` | `amazon_iam/errors/list_policy_tags_error.py` |

### client.operations.list_profiles

- **Route**: `GET /profiles`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def list_profiles(*, next_token: str | None = None, page_size: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `page_size` — query `pageSize`
- **Returns (parsed)**: `ListProfilesResponse`
- **Returns (raw)**: `ApiResult[ListProfilesResponse, ListProfilesErrorBody]`
- **Error**: `ListProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListProfilesResponse` | `amazon_iam/models/list_profiles_response.py` |
| `ListProfilesErrorBody` | `amazon_iam/errors/list_profiles_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.operations.list_role_tags

- **Route**: `POST /?Action=ListRoleTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_role_tags(body: ActionListRoleTagsRequest | ActionListRoleTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRoleTagsErrorBody]`
- **Error**: `ListRoleTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListRoleTagsRequest` | `amazon_iam/models/action_list_role_tags_request.py` |
| `ActionListRoleTagsRequestDict` | `amazon_iam/models/action_list_role_tags_request.py` |
| `ListRoleTagsErrorBody` | `amazon_iam/errors/list_role_tags_error.py` |

### client.operations.list_saml_provider_tags

- **Route**: `POST /?Action=ListSAMLProviderTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_saml_provider_tags(body: ActionListSamlProviderTagsRequest | ActionListSamlProviderTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSamlProviderTagsErrorBody]`
- **Error**: `ListSamlProviderTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListSamlProviderTagsRequest` | `amazon_iam/models/action_list_saml_provider_tags_request.py` |
| `ActionListSamlProviderTagsRequestDict` | `amazon_iam/models/action_list_saml_provider_tags_request.py` |
| `ListSamlProviderTagsErrorBody` | `amazon_iam/errors/list_saml_provider_tags_error.py` |

### client.operations.list_server_certificate_tags

- **Route**: `POST /?Action=ListServerCertificateTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_server_certificate_tags(body: ActionListServerCertificateTagsRequest | ActionListServerCertificateTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListServerCertificateTagsErrorBody]`
- **Error**: `ListServerCertificateTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListServerCertificateTagsRequest` | `amazon_iam/models/action_list_server_certificate_tags_request.py` |
| `ActionListServerCertificateTagsRequestDict` | `amazon_iam/models/action_list_server_certificate_tags_request.py` |
| `ListServerCertificateTagsErrorBody` | `amazon_iam/errors/list_server_certificate_tags_error.py` |

### client.operations.list_subjects

- **Route**: `GET /subjects`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def list_subjects(*, next_token: str | None = None, page_size: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `page_size` — query `pageSize`
- **Returns (parsed)**: `ListSubjectsResponse`
- **Returns (raw)**: `ApiResult[ListSubjectsResponse, ListSubjectsErrorBody]`
- **Error**: `ListSubjectsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSubjectsResponse` | `amazon_iam/models/list_subjects_response.py` |
| `ListSubjectsErrorBody` | `amazon_iam/errors/list_subjects_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.operations.list_tags_for_resource

- **Route**: `GET /ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — query `resourceArn`
- **Returns (parsed)**: `ListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTagsForResourceResponse` | `amazon_iam/models/list_tags_for_resource_response.py` |
| `ListTagsForResourceErrorBody` | `amazon_iam/errors/list_tags_for_resource_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.operations.list_trust_anchors

- **Route**: `GET /trustanchors`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def list_trust_anchors(*, next_token: str | None = None, page_size: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `page_size` — query `pageSize`
- **Returns (parsed)**: `ListTrustAnchorsResponse`
- **Returns (raw)**: `ApiResult[ListTrustAnchorsResponse, ListTrustAnchorsErrorBody]`
- **Error**: `ListTrustAnchorsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTrustAnchorsResponse` | `amazon_iam/models/list_trust_anchors_response.py` |
| `ListTrustAnchorsErrorBody` | `amazon_iam/errors/list_trust_anchors_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.operations.list_user_tags

- **Route**: `POST /?Action=ListUserTags`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_user_tags(body: ActionListUserTagsRequest | ActionListUserTagsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListUserTagsErrorBody]`
- **Error**: `ListUserTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListUserTagsRequest` | `amazon_iam/models/action_list_user_tags_request.py` |
| `ActionListUserTagsRequestDict` | `amazon_iam/models/action_list_user_tags_request.py` |
| `ListUserTagsErrorBody` | `amazon_iam/errors/list_user_tags_error.py` |

### client.operations.put_account_properties

- **Route**: `POST /?Action=PutAccountProperties`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_account_properties(body: ActionPutAccountPropertiesRequest | ActionPutAccountPropertiesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutAccountPropertiesErrorBody]`
- **Error**: `PutAccountPropertiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionPutAccountPropertiesRequest` | `amazon_iam/models/action_put_account_properties_request.py` |
| `ActionPutAccountPropertiesRequestDict` | `amazon_iam/models/action_put_account_properties_request.py` |
| `PutAccountPropertiesErrorBody` | `amazon_iam/errors/put_account_properties_error.py` |

### client.operations.put_attribute_mapping

- **Route**: `PUT /profiles/{profileId}/mappings`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def put_attribute_mapping(profile_id: str, *, body: ProfilesMappingsRequest | ProfilesMappingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `profile_id`
- **Params**: `profile_id` — path `profileId` · `body` — JSON body
- **Returns (parsed)**: `PutAttributeMappingResponse`
- **Returns (raw)**: `ApiResult[PutAttributeMappingResponse, PutAttributeMappingErrorBody]`
- **Error**: `PutAttributeMappingErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ProfilesMappingsRequest` | `amazon_iam/models/profiles_mappings_request.py` |
| `ProfilesMappingsRequestDict` | `amazon_iam/models/profiles_mappings_request.py` |
| `PutAttributeMappingResponse` | `amazon_iam/models/put_attribute_mapping_response.py` |
| `PutAttributeMappingErrorBody` | `amazon_iam/errors/put_attribute_mapping_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.operations.put_notification_settings

- **Route**: `PATCH /put-notifications-settings`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def put_notification_settings(*, body: PutNotificationsSettingsRequest | PutNotificationsSettingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `PutNotificationSettingsResponse`
- **Returns (raw)**: `ApiResult[PutNotificationSettingsResponse, PutNotificationSettingsErrorBody]`
- **Error**: `PutNotificationSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `PutNotificationsSettingsRequest` | `amazon_iam/models/put_notifications_settings_request.py` |
| `PutNotificationsSettingsRequestDict` | `amazon_iam/models/put_notifications_settings_request.py` |
| `PutNotificationSettingsResponse` | `amazon_iam/models/put_notification_settings_response.py` |
| `PutNotificationSettingsErrorBody` | `amazon_iam/errors/put_notification_settings_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.operations.put_role_permissions_boundary

- **Route**: `POST /?Action=PutRolePermissionsBoundary`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_role_permissions_boundary(body: ActionPutRolePermissionsBoundaryRequest | ActionPutRolePermissionsBoundaryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutRolePermissionsBoundaryErrorBody]`
- **Error**: `PutRolePermissionsBoundaryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionPutRolePermissionsBoundaryRequest` | `amazon_iam/models/action_put_role_permissions_boundary_request.py` |
| `ActionPutRolePermissionsBoundaryRequestDict` | `amazon_iam/models/action_put_role_permissions_boundary_request.py` |
| `PutRolePermissionsBoundaryErrorBody` | `amazon_iam/errors/put_role_permissions_boundary_error.py` |

### client.operations.put_user_permissions_boundary

- **Route**: `POST /?Action=PutUserPermissionsBoundary`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_user_permissions_boundary(body: ActionPutUserPermissionsBoundaryRequest | ActionPutUserPermissionsBoundaryRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutUserPermissionsBoundaryErrorBody]`
- **Error**: `PutUserPermissionsBoundaryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionPutUserPermissionsBoundaryRequest` | `amazon_iam/models/action_put_user_permissions_boundary_request.py` |
| `ActionPutUserPermissionsBoundaryRequestDict` | `amazon_iam/models/action_put_user_permissions_boundary_request.py` |
| `PutUserPermissionsBoundaryErrorBody` | `amazon_iam/errors/put_user_permissions_boundary_error.py` |

### client.operations.remove_client_id_from_open_id_connect_provider

- **Route**: `POST /?Action=RemoveClientIDFromOpenIDConnectProvider`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def remove_client_id_from_open_id_connect_provider(body: ActionRemoveClientIdFromOpenIdConnectProviderRequest | ActionRemoveClientIdFromOpenIdConnectProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveClientIdFromOpenIdConnectProviderErrorBody]`
- **Error**: `RemoveClientIdFromOpenIdConnectProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRemoveClientIdFromOpenIdConnectProviderRequest` | `amazon_iam/models/action_remove_client_id_from_open_id_connect_provider_request.py` |
| `ActionRemoveClientIdFromOpenIdConnectProviderRequestDict` | `amazon_iam/models/action_remove_client_id_from_open_id_connect_provider_request.py` |
| `RemoveClientIdFromOpenIdConnectProviderErrorBody` | `amazon_iam/errors/remove_client_id_from_open_id_connect_provider_error.py` |

### client.operations.reset_notification_settings

- **Route**: `PATCH /reset-notifications-settings`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def reset_notification_settings(*, body: ResetNotificationsSettingsRequest | ResetNotificationsSettingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ResetNotificationSettingsResponse`
- **Returns (raw)**: `ApiResult[ResetNotificationSettingsResponse, ResetNotificationSettingsErrorBody]`
- **Error**: `ResetNotificationSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResetNotificationsSettingsRequest` | `amazon_iam/models/reset_notifications_settings_request.py` |
| `ResetNotificationsSettingsRequestDict` | `amazon_iam/models/reset_notifications_settings_request.py` |
| `ResetNotificationSettingsResponse` | `amazon_iam/models/reset_notification_settings_response.py` |
| `ResetNotificationSettingsErrorBody` | `amazon_iam/errors/reset_notification_settings_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.operations.resync_mfa_device

- **Route**: `POST /?Action=ResyncMFADevice`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def resync_mfa_device(body: ActionResyncMfaDeviceRequest | ActionResyncMfaDeviceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ResyncMfaDeviceErrorBody]`
- **Error**: `ResyncMfaDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [403, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionResyncMfaDeviceRequest` | `amazon_iam/models/action_resync_mfa_device_request.py` |
| `ActionResyncMfaDeviceRequestDict` | `amazon_iam/models/action_resync_mfa_device_request.py` |
| `ResyncMfaDeviceErrorBody` | `amazon_iam/errors/resync_mfa_device_error.py` |

### client.operations.send_delegation_token

- **Route**: `POST /?Action=SendDelegationToken`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def send_delegation_token(body: ActionSendDelegationTokenRequest | ActionSendDelegationTokenRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SendDelegationTokenErrorBody]`
- **Error**: `SendDelegationTokenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSendDelegationTokenRequest` | `amazon_iam/models/action_send_delegation_token_request.py` |
| `ActionSendDelegationTokenRequestDict` | `amazon_iam/models/action_send_delegation_token_request.py` |
| `SendDelegationTokenErrorBody` | `amazon_iam/errors/send_delegation_token_error.py` |

### client.operations.set_default_policy_version

- **Route**: `POST /?Action=SetDefaultPolicyVersion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def set_default_policy_version(body: ActionSetDefaultPolicyVersionRequest | ActionSetDefaultPolicyVersionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetDefaultPolicyVersionErrorBody]`
- **Error**: `SetDefaultPolicyVersionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSetDefaultPolicyVersionRequest` | `amazon_iam/models/action_set_default_policy_version_request.py` |
| `ActionSetDefaultPolicyVersionRequestDict` | `amazon_iam/models/action_set_default_policy_version_request.py` |
| `SetDefaultPolicyVersionErrorBody` | `amazon_iam/errors/set_default_policy_version_error.py` |

### client.operations.set_security_token_service_preferences

- **Route**: `POST /?Action=SetSecurityTokenServicePreferences`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def set_security_token_service_preferences(body: ActionSetSecurityTokenServicePreferencesRequest | ActionSetSecurityTokenServicePreferencesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetSecurityTokenServicePreferencesErrorBody]`
- **Error**: `SetSecurityTokenServicePreferencesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSetSecurityTokenServicePreferencesRequest` | `amazon_iam/models/action_set_security_token_service_preferences_request.py` |
| `ActionSetSecurityTokenServicePreferencesRequestDict` | `amazon_iam/models/action_set_security_token_service_preferences_request.py` |
| `SetSecurityTokenServicePreferencesErrorBody` | `amazon_iam/errors/set_security_token_service_preferences_error.py` |

### client.operations.simulate_custom_policy

- **Route**: `POST /?Action=SimulateCustomPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def simulate_custom_policy(body: ActionSimulateCustomPolicyRequest | ActionSimulateCustomPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SimulateCustomPolicyErrorBody]`
- **Error**: `SimulateCustomPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSimulateCustomPolicyRequest` | `amazon_iam/models/action_simulate_custom_policy_request.py` |
| `ActionSimulateCustomPolicyRequestDict` | `amazon_iam/models/action_simulate_custom_policy_request.py` |
| `SimulateCustomPolicyErrorBody` | `amazon_iam/errors/simulate_custom_policy_error.py` |

### client.operations.simulate_principal_policy

- **Route**: `POST /?Action=SimulatePrincipalPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def simulate_principal_policy(body: ActionSimulatePrincipalPolicyRequest | ActionSimulatePrincipalPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SimulatePrincipalPolicyErrorBody]`
- **Error**: `SimulatePrincipalPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionSimulatePrincipalPolicyRequest` | `amazon_iam/models/action_simulate_principal_policy_request.py` |
| `ActionSimulatePrincipalPolicyRequestDict` | `amazon_iam/models/action_simulate_principal_policy_request.py` |
| `SimulatePrincipalPolicyErrorBody` | `amazon_iam/errors/simulate_principal_policy_error.py` |

### client.operations.tag_resource

- **Route**: `POST /TagResource`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def tag_resource(*, body: TagResourceRequest | TagResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `TooManyTagsException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagResourceRequest` | `amazon_iam/models/tag_resource_request.py` |
| `TagResourceRequestDict` | `amazon_iam/models/tag_resource_request.py` |
| `TagResourceErrorBody` | `amazon_iam/errors/tag_resource_error.py` |
| `TooManyTagsException` | `amazon_iam/models/too_many_tags_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.operations.untag_resource

- **Route**: `POST /UntagResource`
- **Auth**: `sigv4`
- **Server**: `default_aws_identity_and_access_management_crl_api`
- **Signature**: `def untag_resource(*, body: UntagResourceRequest | UntagResourceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ServiceUnavailableException` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceRequest` | `amazon_iam/models/untag_resource_request.py` |
| `UntagResourceRequestDict` | `amazon_iam/models/untag_resource_request.py` |
| `UntagResourceErrorBody` | `amazon_iam/errors/untag_resource_error.py` |
| `ValidationException` | `amazon_iam/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iam/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iam/models/resource_not_found_exception.py` |
| `ServiceUnavailableException` | `amazon_iam/models/service_unavailable_exception.py` |

### client.operations.update_assume_role_policy

- **Route**: `POST /?Action=UpdateAssumeRolePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_assume_role_policy(body: ActionUpdateAssumeRolePolicyRequest | ActionUpdateAssumeRolePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateAssumeRolePolicyErrorBody]`
- **Error**: `UpdateAssumeRolePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateAssumeRolePolicyRequest` | `amazon_iam/models/action_update_assume_role_policy_request.py` |
| `ActionUpdateAssumeRolePolicyRequestDict` | `amazon_iam/models/action_update_assume_role_policy_request.py` |
| `UpdateAssumeRolePolicyErrorBody` | `amazon_iam/errors/update_assume_role_policy_error.py` |

### client.operations.update_open_id_connect_provider_thumbprint

- **Route**: `POST /?Action=UpdateOpenIDConnectProviderThumbprint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_open_id_connect_provider_thumbprint(body: ActionUpdateOpenIdConnectProviderThumbprintRequest | ActionUpdateOpenIdConnectProviderThumbprintRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateOpenIdConnectProviderThumbprintErrorBody]`
- **Error**: `UpdateOpenIdConnectProviderThumbprintErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateOpenIdConnectProviderThumbprintRequest` | `amazon_iam/models/action_update_open_id_connect_provider_thumbprint_request.py` |
| `ActionUpdateOpenIdConnectProviderThumbprintRequestDict` | `amazon_iam/models/action_update_open_id_connect_provider_thumbprint_request.py` |
| `UpdateOpenIdConnectProviderThumbprintErrorBody` | `amazon_iam/errors/update_open_id_connect_provider_thumbprint_error.py` |

### client.operations.update_role_description

- **Route**: `POST /?Action=UpdateRoleDescription`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_role_description(body: ActionUpdateRoleDescriptionRequest | ActionUpdateRoleDescriptionRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateRoleDescriptionErrorBody]`
- **Error**: `UpdateRoleDescriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateRoleDescriptionRequest` | `amazon_iam/models/action_update_role_description_request.py` |
| `ActionUpdateRoleDescriptionRequestDict` | `amazon_iam/models/action_update_role_description_request.py` |
| `UpdateRoleDescriptionErrorBody` | `amazon_iam/errors/update_role_description_error.py` |

### client.operations.upload_ssh_public_key

- **Route**: `POST /?Action=UploadSSHPublicKey`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def upload_ssh_public_key(body: ActionUploadSshPublicKeyRequest | ActionUploadSshPublicKeyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UploadSshPublicKeyErrorBody]`
- **Error**: `UploadSshPublicKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUploadSshPublicKeyRequest` | `amazon_iam/models/action_upload_ssh_public_key_request.py` |
| `ActionUploadSshPublicKeyRequestDict` | `amazon_iam/models/action_upload_ssh_public_key_request.py` |
| `UploadSshPublicKeyErrorBody` | `amazon_iam/errors/upload_ssh_public_key_error.py` |

### client.operations.upload_server_certificate

- **Route**: `POST /?Action=UploadServerCertificate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def upload_server_certificate(body: ActionUploadServerCertificateRequest | ActionUploadServerCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UploadServerCertificateErrorBody]`
- **Error**: `UploadServerCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUploadServerCertificateRequest` | `amazon_iam/models/action_upload_server_certificate_request.py` |
| `ActionUploadServerCertificateRequestDict` | `amazon_iam/models/action_upload_server_certificate_request.py` |
| `UploadServerCertificateErrorBody` | `amazon_iam/errors/upload_server_certificate_error.py` |

### client.operations.upload_signing_certificate

- **Route**: `POST /?Action=UploadSigningCertificate`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def upload_signing_certificate(body: ActionUploadSigningCertificateRequest | ActionUploadSigningCertificateRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UploadSigningCertificateErrorBody]`
- **Error**: `UploadSigningCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUploadSigningCertificateRequest` | `amazon_iam/models/action_upload_signing_certificate_request.py` |
| `ActionUploadSigningCertificateRequestDict` | `amazon_iam/models/action_upload_signing_certificate_request.py` |
| `UploadSigningCertificateErrorBody` | `amazon_iam/errors/upload_signing_certificate_error.py` |

