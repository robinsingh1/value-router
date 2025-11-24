#!/usr/bin/env python3
"""
Example demonstrating value-based routing with Value Router SDK.

This example shows how to specify value preferences when making LLM requests,
including inference location, sustainability, and ethical sourcing preferences.
"""

import os
from valuerouter import OpenRouter


def basic_example():
    """Basic example with value preferences."""
    client = OpenRouter(api_key=os.getenv("OPENROUTER_API_KEY", ""))

    response = client.chat.send(
        model="anthropic/claude-3.5-sonnet",
        messages=[
            {"role": "user", "content": "What is the capital of France?"}
        ],
        values={
            "inference-location": "us-west",
            "carbon-neutral": True,
            "eco-friendly": True,
            "woman-owned": True
        }
    )

    print("Basic Example Response:")
    print(response.choices[0].message.content)
    print("\n" + "="*80 + "\n")


def regional_preference_example():
    """Example with regional preferences."""
    client = OpenRouter(api_key=os.getenv("OPENROUTER_API_KEY", ""))

    response = client.chat.send(
        model="anthropic/claude-3.5-sonnet",
        messages=[
            {"role": "user", "content": "Explain quantum computing in simple terms."}
        ],
        values={
            "inference-location": "eu-central",
            "carbon-neutral": True
        }
    )

    print("Regional Preference Example:")
    print(response.choices[0].message.content)
    print("\n" + "="*80 + "\n")


def sustainability_focus_example():
    """Example focused on sustainability values."""
    client = OpenRouter(api_key=os.getenv("OPENROUTER_API_KEY", ""))

    response = client.chat.send(
        model="anthropic/claude-3.5-sonnet",
        messages=[
            {"role": "user", "content": "Tell me about renewable energy."}
        ],
        values={
            "eco-friendly": True,
            "carbon-neutral": True
        }
    )

    print("Sustainability Focus Example:")
    print(response.choices[0].message.content)
    print("\n" + "="*80 + "\n")


async def async_example():
    """Async example with value preferences."""
    import asyncio

    client = OpenRouter(api_key=os.getenv("OPENROUTER_API_KEY", ""))

    response = await client.chat.send_async(
        model="anthropic/claude-3.5-sonnet",
        messages=[
            {"role": "user", "content": "What is machine learning?"}
        ],
        values={
            "inference-location": "us-east",
            "woman-owned": True,
            "eco-friendly": True
        }
    )

    print("Async Example Response:")
    print(response.choices[0].message.content)
    print("\n" + "="*80 + "\n")


def streaming_example():
    """Streaming example with value preferences."""
    client = OpenRouter(api_key=os.getenv("OPENROUTER_API_KEY", ""))

    print("Streaming Example:")
    stream = client.chat.send(
        model="anthropic/claude-3.5-sonnet",
        messages=[
            {"role": "user", "content": "Write a short poem about nature."}
        ],
        values={
            "eco-friendly": True,
            "carbon-neutral": True
        },
        stream=True
    )

    for chunk in stream:
        if chunk.choices and chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)

    print("\n" + "="*80 + "\n")


def no_values_example():
    """Example without values parameter (backwards compatible)."""
    client = OpenRouter(api_key=os.getenv("OPENROUTER_API_KEY", ""))

    response = client.chat.send(
        model="anthropic/claude-3.5-sonnet",
        messages=[
            {"role": "user", "content": "Hello, world!"}
        ]
    )

    print("No Values Example (Backwards Compatible):")
    print(response.choices[0].message.content)
    print("\n" + "="*80 + "\n")


if __name__ == "__main__":
    print("Value Router SDK Examples")
    print("=" * 80)
    print()

    # Check for API key
    if not os.getenv("OPENROUTER_API_KEY"):
        print("ERROR: Please set OPENROUTER_API_KEY environment variable")
        print("export OPENROUTER_API_KEY='your-api-key'")
        exit(1)

    # Run examples
    try:
        basic_example()
        regional_preference_example()
        sustainability_focus_example()
        no_values_example()
        # streaming_example()  # Uncomment to test streaming

        # Async example
        # import asyncio
        # asyncio.run(async_example())

    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
