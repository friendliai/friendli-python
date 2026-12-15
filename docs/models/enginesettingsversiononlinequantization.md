# EngineSettingsVersionOnlineQuantization

Quantizes the model at runtime to reduce GPU memory usage without sacrificing performance. With `OFF`, a pre-quantized model runs as is, in its own quantization.

## Example Usage

```python
from friendli_core.models import EngineSettingsVersionOnlineQuantization
value: EngineSettingsVersionOnlineQuantization = "8BIT"
```


## Values

- `"8BIT"`
- `"4BIT"`
- `"OFF"`
