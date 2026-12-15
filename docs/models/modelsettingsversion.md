# ModelSettingsVersion


## Fields

| Field                                                                              | Type                                                                               | Required                                                                           | Description                                                                        |
| ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| `base`                                                                             | [models.EndpointModelVersion](../models/endpointmodelversion.md)                   | :heavy_check_mark:                                                                 | N/A                                                                                |
| `adapters`                                                                         | List[[models.LoraAdapter](../models/loraadapter.md)]                               | :heavy_check_mark:                                                                 | LoRA adapters served on top of `base`. Each `route` must be unique.                |
| `custom_chat_template`                                                             | *Nullable[str]*                                                                    | :heavy_check_mark:                                                                 | Custom chat template. Jinja content. `null` when the model's own template is used. |