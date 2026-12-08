<!-- Generated file — do not edit; regenerated with the SDK. -->

# VirtualMfaDeviceApi — operations

Accessor: `client.virtual_mfa_device_api` · Source: `amazon_iam/apis/virtual_mfa_device_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.virtual_mfa_device_api.create_virtual_mfa_device

- **Route**: `POST /?Action=CreateVirtualMFADevice`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_virtual_mfa_device(body: ActionCreateVirtualMfaDeviceRequest | ActionCreateVirtualMfaDeviceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateVirtualMfaDeviceErrorBody]`
- **Error**: `CreateVirtualMfaDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateVirtualMfaDeviceRequest` | `amazon_iam/models/action_create_virtual_mfa_device_request.py` |
| `ActionCreateVirtualMfaDeviceRequestDict` | `amazon_iam/models/action_create_virtual_mfa_device_request.py` |
| `CreateVirtualMfaDeviceErrorBody` | `amazon_iam/errors/create_virtual_mfa_device_error.py` |

### client.virtual_mfa_device_api.delete_virtual_mfa_device

- **Route**: `POST /?Action=DeleteVirtualMFADevice`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_virtual_mfa_device(body: ActionDeleteVirtualMfaDeviceRequest | ActionDeleteVirtualMfaDeviceRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteVirtualMfaDeviceErrorBody]`
- **Error**: `DeleteVirtualMfaDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteVirtualMfaDeviceRequest` | `amazon_iam/models/action_delete_virtual_mfa_device_request.py` |
| `ActionDeleteVirtualMfaDeviceRequestDict` | `amazon_iam/models/action_delete_virtual_mfa_device_request.py` |
| `DeleteVirtualMfaDeviceErrorBody` | `amazon_iam/errors/delete_virtual_mfa_device_error.py` |

### client.virtual_mfa_device_api.list_virtual_mfa_devices

- **Route**: `POST /?Action=ListVirtualMFADevices`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_virtual_mfa_devices(body: ActionListVirtualMfaDevicesRequest | ActionListVirtualMfaDevicesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ActionListVirtualMfaDevicesRequest` | `amazon_iam/models/action_list_virtual_mfa_devices_request.py` |
| `ActionListVirtualMfaDevicesRequestDict` | `amazon_iam/models/action_list_virtual_mfa_devices_request.py` |

