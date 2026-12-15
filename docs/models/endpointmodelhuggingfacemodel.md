# EndpointModelHuggingFaceModel


## Fields

| Field                                                                            | Type                                                                             | Required                                                                         | Description                                                                      |
| -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| `type`                                                                           | [models.EndpointModelTypeHuggingFace](../models/endpointmodeltypehuggingface.md) | :heavy_check_mark:                                                               | A model from a Hugging Face model repo.                                          |
| `repo`                                                                           | *str*                                                                            | :heavy_check_mark:                                                               | Hugging Face model repo (e.g. `meta-llama/Llama-3.1-8B-Instruct`).               |
| `revision`                                                                       | *Optional[str]*                                                                  | :heavy_minus_sign:                                                               | Commit hash or revision of the Hugging Face model repo (e.g. `main`).            |