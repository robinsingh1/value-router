# Value Router SDK

The Value Router SDK is a Python toolkit forked from OpenRouter that adds support for value-based routing of LLM requests. It allows you to specify preferences for inference location, sustainability, ethical sourcing, and other values when making AI requests.

## Features

- **Value-Based Routing**: Specify preferences like inference location, woman-owned businesses, eco-friendly infrastructure, and carbon-neutral operations
- **OpenAI-Compatible API**: Drop-in replacement for OpenAI's API with additional value parameters
- **300+ Models**: Access to over 300 models across multiple providers
- **Type-Safe**: Full type hints and Pydantic validation

## Installation

### uv

```bash
uv add value-router
```

### pip

```bash
pip install value-router
```

### Poetry

```bash
poetry add value-router
```

## Quick Start

```python
from valuerouter import OpenRouter

# Initialize the client
client = OpenRouter(api_key="your-api-key")

# Make a request with value preferences
response = client.chat.send(
    model="anthropic/claude-3.5-sonnet",
    messages=[
        {"role": "user", "content": "Hello, world!"}
    ],
    values={
        "inference-location": "us-west",
        "carbon-neutral": True,
        "eco-friendly": True,
        "woman-owned": True
    }
)

print(response.choices[0].message.content)
```

## Value Parameters

The `values` parameter accepts a dictionary with the following optional fields:

- `inference-location`: Preferred geographic location for inference (e.g., "us-west", "eu-central")
- `woman-owned`: Boolean indicating preference for woman-owned businesses
- `eco-friendly`: Boolean indicating preference for eco-friendly infrastructure
- `carbon-neutral`: Boolean indicating preference for carbon-neutral operations
- Custom fields: Add your own value criteria as needed

## API Compatibility

Value Router maintains full compatibility with the OpenRouter/OpenAI API. The `values` parameter is optional and won't affect existing code:

```python
# Standard usage (without values) works exactly as before
response = client.chat.send(
    model="anthropic/claude-3.5-sonnet",
    messages=[{"role": "user", "content": "Hello!"}]
)
```

## Documentation

For detailed documentation, visit:
- [OpenRouter API Reference](https://openrouter.ai/docs/api-reference)
- [Value Router GitHub](https://github.com/yourusername/value-router)

## License

Apache-2.0

## Credits

This project is a fork of [OpenRouter Python SDK](https://github.com/OpenRouterTeam/python-sdk) with added support for value-based routing preferences.
