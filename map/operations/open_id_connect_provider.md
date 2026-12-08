<!-- Generated file — do not edit; regenerated with the SDK. -->

# OpenIdConnectProvider — operations

Accessor: `client.open_id_connect_provider` · Source: `amazon_iam/apis/open_id_connect_provider.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.open_id_connect_provider.create_open_id_connect_provider

- **Route**: `POST /?Action=CreateOpenIDConnectProvider`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_open_id_connect_provider(body: ActionCreateOpenIdConnectProviderRequest | ActionCreateOpenIdConnectProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateOpenIdConnectProviderErrorBody]`
- **Error**: `CreateOpenIdConnectProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateOpenIdConnectProviderRequest` | `amazon_iam/models/action_create_open_id_connect_provider_request.py` |
| `ActionCreateOpenIdConnectProviderRequestDict` | `amazon_iam/models/action_create_open_id_connect_provider_request.py` |
| `CreateOpenIdConnectProviderErrorBody` | `amazon_iam/errors/create_open_id_connect_provider_error.py` |

### client.open_id_connect_provider.delete_open_id_connect_provider

- **Route**: `POST /?Action=DeleteOpenIDConnectProvider`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_open_id_connect_provider(body: ActionDeleteOpenIdConnectProviderRequest | ActionDeleteOpenIdConnectProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteOpenIdConnectProviderErrorBody]`
- **Error**: `DeleteOpenIdConnectProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteOpenIdConnectProviderRequest` | `amazon_iam/models/action_delete_open_id_connect_provider_request.py` |
| `ActionDeleteOpenIdConnectProviderRequestDict` | `amazon_iam/models/action_delete_open_id_connect_provider_request.py` |
| `DeleteOpenIdConnectProviderErrorBody` | `amazon_iam/errors/delete_open_id_connect_provider_error.py` |

### client.open_id_connect_provider.get_open_id_connect_provider

- **Route**: `POST /?Action=GetOpenIDConnectProvider`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_open_id_connect_provider(body: ActionGetOpenIdConnectProviderRequest | ActionGetOpenIdConnectProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetOpenIdConnectProviderErrorBody]`
- **Error**: `GetOpenIdConnectProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetOpenIdConnectProviderRequest` | `amazon_iam/models/action_get_open_id_connect_provider_request.py` |
| `ActionGetOpenIdConnectProviderRequestDict` | `amazon_iam/models/action_get_open_id_connect_provider_request.py` |
| `GetOpenIdConnectProviderErrorBody` | `amazon_iam/errors/get_open_id_connect_provider_error.py` |

### client.open_id_connect_provider.list_open_id_connect_providers

- **Route**: `POST /?Action=ListOpenIDConnectProviders`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_open_id_connect_providers(body: ActionListOpenIdConnectProvidersRequest | ActionListOpenIdConnectProvidersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListOpenIdConnectProvidersErrorBody]`
- **Error**: `ListOpenIdConnectProvidersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListOpenIdConnectProvidersRequest` | `amazon_iam/models/action_list_open_id_connect_providers_request.py` |
| `ActionListOpenIdConnectProvidersRequestDict` | `amazon_iam/models/action_list_open_id_connect_providers_request.py` |
| `ListOpenIdConnectProvidersErrorBody` | `amazon_iam/errors/list_open_id_connect_providers_error.py` |

### client.open_id_connect_provider.tag_open_id_connect_provider

- **Route**: `POST /?Action=TagOpenIDConnectProvider`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_open_id_connect_provider(body: ActionTagOpenIdConnectProviderRequest | ActionTagOpenIdConnectProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagOpenIdConnectProviderErrorBody]`
- **Error**: `TagOpenIdConnectProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionTagOpenIdConnectProviderRequest` | `amazon_iam/models/action_tag_open_id_connect_provider_request.py` |
| `ActionTagOpenIdConnectProviderRequestDict` | `amazon_iam/models/action_tag_open_id_connect_provider_request.py` |
| `TagOpenIdConnectProviderErrorBody` | `amazon_iam/errors/tag_open_id_connect_provider_error.py` |

### client.open_id_connect_provider.untag_open_id_connect_provider

- **Route**: `POST /?Action=UntagOpenIDConnectProvider`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_open_id_connect_provider(body: ActionUntagOpenIdConnectProviderRequest | ActionUntagOpenIdConnectProviderRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagOpenIdConnectProviderErrorBody]`
- **Error**: `UntagOpenIdConnectProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUntagOpenIdConnectProviderRequest` | `amazon_iam/models/action_untag_open_id_connect_provider_request.py` |
| `ActionUntagOpenIdConnectProviderRequestDict` | `amazon_iam/models/action_untag_open_id_connect_provider_request.py` |
| `UntagOpenIdConnectProviderErrorBody` | `amazon_iam/errors/untag_open_id_connect_provider_error.py` |

