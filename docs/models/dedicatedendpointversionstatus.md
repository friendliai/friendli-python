# DedicatedEndpointVersionStatus

The result of rolling out this version. It stays after the version's replicas are gone, so it is where a failed update shows; the endpoint may keep `RUNNING` on the previous version.

- `PENDING`: Waiting to roll out.
- `APPLYING`: Rolling out. Stays `APPLYING` while the endpoint sleeps or is stopped, and continues when it wakes or starts.
- `ROLLING_BACK`: Rolling back.
- `APPLIED`: Rolled out, on its own or as part of a later version built on it.
- `FAILED`: Failed to roll out.
- `CANCELLED`: Not rolled out, because another version replaced it before its rollout finished. That happens when you apply another version, or when a later version built on it fails.

## Example Usage

```python
from friendli_core.models import DedicatedEndpointVersionStatus
value: DedicatedEndpointVersionStatus = "PENDING"
```


## Values

- `"PENDING"`
- `"APPLYING"`
- `"ROLLING_BACK"`
- `"APPLIED"`
- `"FAILED"`
- `"CANCELLED"`
