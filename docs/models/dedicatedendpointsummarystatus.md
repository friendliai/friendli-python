# DedicatedEndpointSummaryStatus

Where the endpoint is in its lifecycle. Replicas show what is serving and whether it is healthy; a version's `status` shows whether its rollout succeeded.

- `INITIALIZING`: Starting up.
- `RUNNING`: Active, including while it rolls back on its own after a failed rollout. Check replicas for serving health.
- `UPDATING`: Replacing replicas to roll out `desired_version_id`.
- `SLEEPING`: Scaled to zero replicas.
- `WAKING`: Waking from sleep.
- `FAILED`: Not serving. A version failed to roll out and there was no healthy earlier version to fall back to. Find the `FAILED` version in the endpoint's versions and check its `error_code`. Update or apply to change `desired_version_id`, then start. Or delete the endpoint.
- `STOPPING`: Stopping.
- `STOPPED`: Stopped. Start or delete the endpoint.
- `UNKNOWN`: The status could not be determined.

## Example Usage

```python
from friendli_core.models import DedicatedEndpointSummaryStatus
value: DedicatedEndpointSummaryStatus = "UNKNOWN"
```


## Values

- `"UNKNOWN"`
- `"INITIALIZING"`
- `"RUNNING"`
- `"UPDATING"`
- `"SLEEPING"`
- `"WAKING"`
- `"FAILED"`
- `"STOPPING"`
- `"STOPPED"`
