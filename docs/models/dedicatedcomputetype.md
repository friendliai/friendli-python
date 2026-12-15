# DedicatedComputeType


## Fields

| Field                                                                      | Type                                                                       | Required                                                                   | Description                                                                |
| -------------------------------------------------------------------------- | -------------------------------------------------------------------------- | -------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| `id`                                                                       | *str*                                                                      | :heavy_check_mark:                                                         | The ID of the compute instance type. Use it as `compute.instance_type_id`. |
| `accelerator_type`                                                         | *str*                                                                      | :heavy_check_mark:                                                         | The GPU type (e.g. `NVIDIA_H100`).                                         |
| `accelerator_count`                                                        | *int*                                                                      | :heavy_check_mark:                                                         | The number of GPUs per replica.                                            |