# stream-parser

Parse server-sent events from a streaming LLM response and concatenate the content deltas.

```python
from stream_parser import from_text

text = "data: {\"choices\":[{\"delta\":{\"content\":\"Hi\"}}]}\n\ndata: [DONE]\n"
print(from_text(text))  # Hi
```

- Ignores comments (`: keepalive`) and non-data fields.
- Stops at `data: [DONE]`.
- Tolerates empty or malformed delta objects.

`python -m unittest discover -s tests` — 4 tests. MIT licensed.
