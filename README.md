# markdown2feishu

Convert Markdown to Feishu/Lark documents.

## Installation

```bash
pip install markdown2feishu

# With CLI support
pip install markdown2feishu[cli]
```

## Quick Start

### Python API

```python
from markdown2feishu import FeishuClient

client = FeishuClient(
    app_id="your_app_id",
    app_secret="your_app_secret"
)

# Push markdown to Feishu document
doc = await client.push_markdown("# Hello World")
print(doc.url)
```

### CLI

```bash
# Set credentials
export FEISHU_APP_ID="your_app_id"
export FEISHU_APP_SECRET="your_app_secret"

# Push file to Feishu
feishu-md push README.md
```

## Configuration

Credentials can be provided via:
1. Environment variables: `FEISHU_APP_ID`, `FEISHU_APP_SECRET`
2. Config file: `~/.feishu.toml` or `.feishu.toml`
3. Code parameters (highest priority)

## License

MIT
