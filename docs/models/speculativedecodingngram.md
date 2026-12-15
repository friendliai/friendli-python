# SpeculativeDecodingNGram


## Fields

| Field                                                                            | Type                                                                             | Required                                                                         | Description                                                                      |
| -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| `type`                                                                           | [models.SpeculativeDecodingTypeNgram](../models/speculativedecodingtypengram.md) | :heavy_check_mark:                                                               | Drafts tokens from previous tokens.                                              |
| `max_ngram_tokens`                                                               | *int*                                                                            | :heavy_check_mark:                                                               | Number of tokens drafted in advance. Recommended value is `3`.                   |