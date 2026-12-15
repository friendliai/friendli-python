# ModelSettings


## Fields

| Field                                                                      | Type                                                                       | Required                                                                   | Description                                                                |
| -------------------------------------------------------------------------- | -------------------------------------------------------------------------- | -------------------------------------------------------------------------- | -------------------------------------------------------------------------- |
| `base`                                                                     | [models.EndpointModel](../models/endpointmodel.md)                         | :heavy_check_mark:                                                         | N/A                                                                        |
| `adapters`                                                                 | List[[models.LoraAdapter](../models/loraadapter.md)]                       | :heavy_minus_sign:                                                         | LoRA adapters served on top of `base`. Each `route` must be unique.        |
| `custom_chat_template`                                                     | *Optional[str]*                                                            | :heavy_minus_sign:                                                         | Custom chat template. Jinja content. Omit to use the model's own template. |