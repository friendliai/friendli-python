# DedicatedEndpointReplicaStatus

What the replica is doing now. Replicas are the source of truth for which version is serving and whether it is healthy.

- `INITIALIZING_REQUESTING_GPU`: Starting up; waiting for a GPU.
- `INITIALIZING_DOWNLOADING_MODEL`: Starting up; downloading the model.
- `INITIALIZING_ENGINE`: Starting up; starting the inference engine.
- `RUNNING`: Serving requests.
- `ERROR`: A container exited with an error and is restarted automatically.
- `TERMINATING`: Shutting down.

## Example Usage

```python
from friendli_core.models import DedicatedEndpointReplicaStatus
value: DedicatedEndpointReplicaStatus = "INITIALIZING_REQUESTING_GPU"
```


## Values

- `"INITIALIZING_REQUESTING_GPU"`
- `"INITIALIZING_DOWNLOADING_MODEL"`
- `"INITIALIZING_ENGINE"`
- `"RUNNING"`
- `"ERROR"`
- `"TERMINATING"`
