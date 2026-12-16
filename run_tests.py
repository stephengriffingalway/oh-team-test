#!/usr/bin/env python3
"""
Simple test runner to verify the calc module works correctly.
This can be run locally to test the implementation.
"""

import sys
import os

# Add the current directory to Python path so we can import calc
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from calc import add, subtract

def test_add():
    """Test the add function."""
    print("Testing add function...")
    
    # Test positive numbers
    assert add(2, 3) == 5, f"add(2, 3) should be 5, got {add(2, 3)}"
    assert add(10, 15) == 25, f"add(10, 15) should be 25, got {add(10, 15)}"
    
    # Test negative numbers
    assert add(-2, -3) == -5, f"add(-2, -3) should be -5, got {add(-2, -3)}"
    
    # Test mixed numbers
    assert add(5, -3) == 2, f"add(5, -3) should be 2, got {add(5, -3)}"
    assert add(-5, 3) == -2, f"add(-5, 3) should be -2, got {add(-5, 3)}"
    
    # Test with zero
    assert add(0, 0) == 0, f"add(0, 0) should be 0, got {add(0, 0)}"
    assert add(5, 0) == 5, f"add(5, 0) should be 5, got {add(5, 0)}"
    
    print("✓ All add tests passed!")

def test_subtract():
    """Test the subtract function."""
    print("Testing subtract function...")
    
    # Test positive numbers
    assert subtract(5, 3) == 2, f"subtract(5, 3) should be 2, got {subtract(5, 3)}"
    assert subtract(10, 5) == 5, f"subtract(10, 5) should be 5, got {subtract(10, 5)}"
    assert subtract(10, 10) == 0, f"subtract(10, 10) should be 0, got {subtract(10, 10)}"
    
    # Test negative numbers
    assert subtract(-2, -3) == 1, f"subtract(-2, -3) should be 1, got {subtract(-2, -3)}"
    assert subtract(-10, -5) == -5, f"subtract(-10, -5) should be -5, got {subtract(-10, -5)}"
    assert subtract(-5, -5) == 0, f"subtract(-5, -5) should be 0, got {subtract(-5, -5)}"
    
    # Test mixed numbers
    assert subtract(5, -3) == 8, f"subtract(5, -3) should be 8, got {subtract(5, -3)}"
    assert subtract(-5, 3) == -8, f"subtract(-5, 3) should be -8, got {subtract(-5, 3)}"
    assert subtract(10, -10) == 20, f"subtract(10, -10) should be 20, got {subtract(10, -10)}"
    assert subtract(-10, 10) == -20, f"subtract(-10, 10) should be -20, got {subtract(-10, 10)}"
    
    # Test with zero
    assert subtract(0, 0) == 0, f"subtract(0, 0) should be 0, got {subtract(0, 0)}"
    assert subtract(5, 0) == 5, f"subtract(5, 0) should be 5, got {subtract(5, 0)}"
    assert subtract(0, 5) == -5, f"subtract(0, 5) should be -5, got {subtract(0, 5)}"
    assert subtract(-5, 0) == -5, f"subtract(-5, 0) should be -5, got {subtract(-5, 0)}"
    assert subtract(0, -5) == 5, f"subtract(0, -5) should be 5, got {subtract(0, -5)}"
    
    # Test decimal numbers
    assert subtract(5.5, 2.5) == 3.0, f"subtract(5.5, 2.5) should be 3.0, got {subtract(5.5, 2.5)}"
    assert subtract(2.5, -1.5) == 4.0, f"subtract(2.5, -1.5) should be 4.0, got {subtract(2.5, -1.5)}"
    
    # Test large numbers
    assert subtract(1000000, 999999) == 1, f"subtract(1000000, 999999) should be 1, got {subtract(1000000, 999999)}"
    
    # Test edge cases
    assert subtract(0.0001, 0.00005) == 0.00005, f"subtract(0.0001, 0.00005) should be 0.00005, got {subtract(0.0001, 0.00005)}"
    assert subtract(1e10, 1e9) == 9e9, f"subtract(1e10, 1e9) should be 9e9, got {subtract(1e10, 1e9)}"
    
    # Test identity: a - a = 0
    assert subtract(0, 0) == 0, f"subtract(0, 0) should be 0, got {subtract(0, 0)}"
    assert subtract(42, 42) == 0, f"subtract(42, 42) should be 0, got {subtract(42, 42)}"
    assert subtract(-42, -42) == 0, f"subtract(-42, -42) should be 0, got {subtract(-42, -42)}"
    assert subtract(3.14, 3.14) == 0, f"subtract(3.14, 3.14) should be 0, got {subtract(3.14, 3.14)}"
    
    print("✓ All subtract tests passed!")

def test_integration():
    """Test integration between add and subtract."""
    print("Testing integration...")
    
    a, b, c = 10, 5, 3
    
    # (a + b) - c should equal a + (b - c)
    result1 = subtract(add(a, b), c)
    result2 = add(a, subtract(b, c))
    assert result1 == result2, f"Integration test failed: {result1} != {result2}"
    
    # Test specific values
    assert subtract(add(10, 5), 3) == 12, f"Integration test failed: subtract(add(10, 5), 3) should be 12, got {subtract(add(10, 5), 3)}"
    assert add(10, subtract(5, 3)) == 12, f"Integration test failed: add(10, subtract(5, 3)) should be 12, got {add(10, subtract(5, 3))}"
    
    # Test that subtracting reverses addition
    a, b = 10, 5
    assert subtract(add(a, b), b) == a, f"subtract(add(a, b), b) should equal a, got {subtract(add(a, b), b)}"
    assert subtract(add(a, b), a) == b, f"subtract(add(a, b), a) should equal b, got {subtract(add(a, b), a)}"
    
    # Test that adding reverses subtraction
    assert add(subtract(a, b), b) == a, f"add(subtract(a, b), b) should equal a, got {add(subtract(a, b), b)}"
    assert add(b, subtract(a, b)) == a, f"add(b, subtract(a, b)) should equal a, got {add(b, subtract(a, b))}"
    
    print("✓ All integration tests passed!")

if __name__ == "__main__":
    print("Running calc module tests...")
    print("=" * 50)
    
    try:
        test_add()
        test_subtract()
        test_integration()
        
        print("=" * 50)
        print("🎉 ALL TESTS PASSED! 🎉")
        print("The calc module is working correctly!")
        
    except AssertionError as e:
        print(f"❌ TEST FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ ERROR: {e}")
        sys.exit(1)