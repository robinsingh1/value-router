#!/usr/bin/env python3
"""
Simple test script to verify the values parameter works correctly.
"""

import sys
from valuerouter import OpenRouter
from valuerouter.components import ChatGenerationParams


def test_values_parameter():
    """Test that the values parameter is properly handled."""
    print("Testing values parameter...")

    # Test 1: Create ChatGenerationParams with values
    try:
        params = ChatGenerationParams(
            messages=[{"role": "user", "content": "Hello"}],
            model="test-model",
            values={
                "inference-location": "us-west",
                "carbon-neutral": True,
                "eco-friendly": True,
                "woman-owned": True
            }
        )
        print("✓ ChatGenerationParams accepts values parameter")
        print(f"  Values: {params.values}")
    except Exception as e:
        print(f"✗ Error creating ChatGenerationParams with values: {e}")
        return False

    # Test 2: Verify values is optional
    try:
        params_no_values = ChatGenerationParams(
            messages=[{"role": "user", "content": "Hello"}],
            model="test-model"
        )
        print("✓ ChatGenerationParams works without values (optional)")
        print(f"  Values: {params_no_values.values}")
    except Exception as e:
        print(f"✗ Error creating ChatGenerationParams without values: {e}")
        return False

    # Test 3: Verify serialization includes values
    try:
        serialized = params.model_dump()
        if "values" in serialized:
            print("✓ Values included in serialization")
            print(f"  Serialized values: {serialized.get('values')}")
        else:
            print("✗ Values not included in serialization")
            return False
    except Exception as e:
        print(f"✗ Error serializing ChatGenerationParams: {e}")
        return False

    # Test 4: Check that OpenRouter client initializes
    try:
        client = OpenRouter(api_key="test-key")
        print("✓ OpenRouter client initializes successfully")
    except Exception as e:
        print(f"✗ Error initializing OpenRouter client: {e}")
        return False

    print("\n" + "="*60)
    print("All tests passed! ✓")
    print("="*60)
    return True


if __name__ == "__main__":
    success = test_values_parameter()
    sys.exit(0 if success else 1)
