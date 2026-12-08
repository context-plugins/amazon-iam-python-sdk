<!-- Generated file — do not edit; regenerated with the SDK. -->

# ServiceSpecificCredentialApi — operations

Accessor: `client.service_specific_credential_api` · Source: `amazon_iam/apis/service_specific_credential_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.service_specific_credential_api.create_service_specific_credential

- **Route**: `POST /?Action=CreateServiceSpecificCredential`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_service_specific_credential(body: ActionCreateServiceSpecificCredentialRequest | ActionCreateServiceSpecificCredentialRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateServiceSpecificCredentialErrorBody]`
- **Error**: `CreateServiceSpecificCredentialErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateServiceSpecificCredentialRequest` | `amazon_iam/models/action_create_service_specific_credential_request.py` |
| `ActionCreateServiceSpecificCredentialRequestDict` | `amazon_iam/models/action_create_service_specific_credential_request.py` |
| `CreateServiceSpecificCredentialErrorBody` | `amazon_iam/errors/create_service_specific_credential_error.py` |

### client.service_specific_credential_api.delete_service_specific_credential

- **Route**: `POST /?Action=DeleteServiceSpecificCredential`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_service_specific_credential(body: ActionDeleteServiceSpecificCredentialRequest | ActionDeleteServiceSpecificCredentialRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteServiceSpecificCredentialErrorBody]`
- **Error**: `DeleteServiceSpecificCredentialErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteServiceSpecificCredentialRequest` | `amazon_iam/models/action_delete_service_specific_credential_request.py` |
| `ActionDeleteServiceSpecificCredentialRequestDict` | `amazon_iam/models/action_delete_service_specific_credential_request.py` |
| `DeleteServiceSpecificCredentialErrorBody` | `amazon_iam/errors/delete_service_specific_credential_error.py` |

### client.service_specific_credential_api.list_service_specific_credentials

- **Route**: `POST /?Action=ListServiceSpecificCredentials`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_service_specific_credentials(body: ActionListServiceSpecificCredentialsRequest | ActionListServiceSpecificCredentialsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListServiceSpecificCredentialsErrorBody]`
- **Error**: `ListServiceSpecificCredentialsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListServiceSpecificCredentialsRequest` | `amazon_iam/models/action_list_service_specific_credentials_request.py` |
| `ActionListServiceSpecificCredentialsRequestDict` | `amazon_iam/models/action_list_service_specific_credentials_request.py` |
| `ListServiceSpecificCredentialsErrorBody` | `amazon_iam/errors/list_service_specific_credentials_error.py` |

### client.service_specific_credential_api.reset_service_specific_credential

- **Route**: `POST /?Action=ResetServiceSpecificCredential`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def reset_service_specific_credential(body: ActionResetServiceSpecificCredentialRequest | ActionResetServiceSpecificCredentialRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ResetServiceSpecificCredentialErrorBody]`
- **Error**: `ResetServiceSpecificCredentialErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionResetServiceSpecificCredentialRequest` | `amazon_iam/models/action_reset_service_specific_credential_request.py` |
| `ActionResetServiceSpecificCredentialRequestDict` | `amazon_iam/models/action_reset_service_specific_credential_request.py` |
| `ResetServiceSpecificCredentialErrorBody` | `amazon_iam/errors/reset_service_specific_credential_error.py` |

### client.service_specific_credential_api.update_service_specific_credential

- **Route**: `POST /?Action=UpdateServiceSpecificCredential`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_service_specific_credential(body: ActionUpdateServiceSpecificCredentialRequest | ActionUpdateServiceSpecificCredentialRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateServiceSpecificCredentialErrorBody]`
- **Error**: `UpdateServiceSpecificCredentialErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateServiceSpecificCredentialRequest` | `amazon_iam/models/action_update_service_specific_credential_request.py` |
| `ActionUpdateServiceSpecificCredentialRequestDict` | `amazon_iam/models/action_update_service_specific_credential_request.py` |
| `UpdateServiceSpecificCredentialErrorBody` | `amazon_iam/errors/update_service_specific_credential_error.py` |

