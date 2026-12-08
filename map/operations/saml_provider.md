<!-- Generated file — do not edit; regenerated with the SDK. -->

# SamlProvider — operations

Accessor: `client.saml_provider` · Source: `amazon_iam/apis/saml_provider.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.saml_provider.create_saml_provider

- **Route**: `POST /?Action=CreateSAMLProvider`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_saml_provider(body: ActionCreateSamlProviderRequest | ActionCreateSamlProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateSamlProviderErrorBody]`
- **Error**: `CreateSamlProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateSamlProviderRequest` | `amazon_iam/models/action_create_saml_provider_request.py` |
| `ActionCreateSamlProviderRequestDict` | `amazon_iam/models/action_create_saml_provider_request.py` |
| `CreateSamlProviderErrorBody` | `amazon_iam/errors/create_saml_provider_error.py` |

### client.saml_provider.delete_saml_provider

- **Route**: `POST /?Action=DeleteSAMLProvider`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_saml_provider(body: ActionDeleteSamlProviderRequest | ActionDeleteSamlProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteSamlProviderErrorBody]`
- **Error**: `DeleteSamlProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteSamlProviderRequest` | `amazon_iam/models/action_delete_saml_provider_request.py` |
| `ActionDeleteSamlProviderRequestDict` | `amazon_iam/models/action_delete_saml_provider_request.py` |
| `DeleteSamlProviderErrorBody` | `amazon_iam/errors/delete_saml_provider_error.py` |

### client.saml_provider.get_saml_provider

- **Route**: `POST /?Action=GetSAMLProvider`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_saml_provider(body: ActionGetSamlProviderRequest | ActionGetSamlProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSamlProviderErrorBody]`
- **Error**: `GetSamlProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetSamlProviderRequest` | `amazon_iam/models/action_get_saml_provider_request.py` |
| `ActionGetSamlProviderRequestDict` | `amazon_iam/models/action_get_saml_provider_request.py` |
| `GetSamlProviderErrorBody` | `amazon_iam/errors/get_saml_provider_error.py` |

### client.saml_provider.list_saml_providers

- **Route**: `POST /?Action=ListSAMLProviders`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_saml_providers(body: ActionListSamlProvidersRequest | ActionListSamlProvidersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSamlProvidersErrorBody]`
- **Error**: `ListSamlProvidersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListSamlProvidersRequest` | `amazon_iam/models/action_list_saml_providers_request.py` |
| `ActionListSamlProvidersRequestDict` | `amazon_iam/models/action_list_saml_providers_request.py` |
| `ListSamlProvidersErrorBody` | `amazon_iam/errors/list_saml_providers_error.py` |

### client.saml_provider.tag_saml_provider

- **Route**: `POST /?Action=TagSAMLProvider`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_saml_provider(body: ActionTagSamlProviderRequest | ActionTagSamlProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagSamlProviderErrorBody]`
- **Error**: `TagSamlProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionTagSamlProviderRequest` | `amazon_iam/models/action_tag_saml_provider_request.py` |
| `ActionTagSamlProviderRequestDict` | `amazon_iam/models/action_tag_saml_provider_request.py` |
| `TagSamlProviderErrorBody` | `amazon_iam/errors/tag_saml_provider_error.py` |

### client.saml_provider.untag_saml_provider

- **Route**: `POST /?Action=UntagSAMLProvider`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_saml_provider(body: ActionUntagSamlProviderRequest | ActionUntagSamlProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagSamlProviderErrorBody]`
- **Error**: `UntagSamlProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUntagSamlProviderRequest` | `amazon_iam/models/action_untag_saml_provider_request.py` |
| `ActionUntagSamlProviderRequestDict` | `amazon_iam/models/action_untag_saml_provider_request.py` |
| `UntagSamlProviderErrorBody` | `amazon_iam/errors/untag_saml_provider_error.py` |

### client.saml_provider.update_saml_provider

- **Route**: `POST /?Action=UpdateSAMLProvider`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_saml_provider(body: ActionUpdateSamlProviderRequest | ActionUpdateSamlProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateSamlProviderErrorBody]`
- **Error**: `UpdateSamlProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateSamlProviderRequest` | `amazon_iam/models/action_update_saml_provider_request.py` |
| `ActionUpdateSamlProviderRequestDict` | `amazon_iam/models/action_update_saml_provider_request.py` |
| `UpdateSamlProviderErrorBody` | `amazon_iam/errors/update_saml_provider_error.py` |

