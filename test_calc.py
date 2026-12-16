import pytest
from calc import add, subtract


class TestAdd:
    """Tests for the add function."""
    
    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        assert add(2, 3) == 5
        assert add(10, 15) == 25
        assert add(100, 200) == 300
    
    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        assert add(-2, -3) == -5
        assert add(-10, -15) == -25
        assert add(-100, -200) == -300
    
    def test_add_mixed_numbers(self):
        """Test adding positive and negative numbers."""
        assert add(5, -3) == 2
        assert add(-5, 3) == -2
        assert add(10, -10) == 0
        assert add(-100, 100) == 0
    
    def test_add_zero(self):
        """Test adding with zero."""
        assert add(0, 0) == 0
        assert add(5, 0) == 5
        assert add(0, 5) == 5
        assert add(-5, 0) == -5
        assert add(0, -5) == -5
    
    def test_add_decimal_numbers(self):
        """Test adding decimal numbers."""
        assert add(2.5, 3.5) == 6.0
        assert add(0.1, 0.2) == 0.3
        assert add(-1.5, 2.5) == 1.0


class TestSubtract:
    """Tests for the subtract function."""
    
    def test_subtract_positive_numbers(self):
        """Test subtracting two positive numbers."""
        assert subtract(5, 3) == 2
        assert subtract(10, 5) == 5
        assert subtract(100, 50) == 50
        assert subtract(10, 10) == 0
    
    def test_subtract_negative_numbers(self):
        """Test subtracting two negative numbers."""
        assert subtract(-2, -3) == 1  # -2 - (-3) = -2 + 3 = 1
        assert subtract(-10, -5) == -5  # -10 - (-5) = -10 + 5 = -5
        assert subtract(-100, -50) == -50  # -100 - (-50) = -100 + 50 = -50
        assert subtract(-5, -5) == 0
    
    def test_subtract_mixed_numbers(self):
        """Test subtracting positive and negative numbers."""
        assert subtract(5, -3) == 8  # 5 - (-3) = 5 + 3 = 8
        assert subtract(-5, 3) == -8  # -5 - 3 = -8
        assert subtract(10, -10) == 20  # 10 - (-10) = 10 + 10 = 20
        assert subtract(-10, 10) == -20  # -10 - 10 = -20
    
    def test_subtract_zero(self):
        """Test subtracting with zero."""
        assert subtract(0, 0) == 0
        assert subtract(5, 0) == 5
        assert subtract(0, 5) == -5
        assert subtract(-5, 0) == -5
        assert subtract(0, -5) == 5
    
    def test_subtract_decimal_numbers(self):
        """Test subtracting decimal numbers."""
        assert subtract(5.5, 2.5) == 3.0
        assert subtract(10.1, 5.1) == 5.0
        assert subtract(2.5, -1.5) == 4.0
        assert subtract(-2.5, 1.5) == -4.0
    
    def test_subtract_large_numbers(self):
        """Test subtracting large numbers."""
        assert subtract(1000000, 999999) == 1
        assert subtract(999999, 1000000) == -1
        assert subtract(1000000000, 1) == 999999999
    
    def test_subtract_edge_cases(self):
        """Test edge cases for subtraction."""
        # Test with very small numbers
        assert subtract(0.0001, 0.00005) == 0.00005
        assert subtract(-0.0001, -0.00005) == -0.00005
        
        # Test with very large numbers
        assert subtract(1e10, 1e9) == 9e9
        assert subtract(1e15, 1e14) == 9e14
        
        # Test with integers that look like floats
        assert subtract(10.0, 5.0) == 5.0
        assert subtract(10, 5) == 5
        
        # Test identity: a - a = 0
        assert subtract(0, 0) == 0
        assert subtract(42, 42) == 0
        assert subtract(-42, -42) == 0
        assert subtract(3.14, 3.14) == 0


class TestIntegration:
    """Integration tests for calc functions."""
    
    def test_add_and_subtract_combination(self):
        """Test that add and subtract work together correctly."""
        a, b, c = 10, 5, 3
        
        # (a + b) - c should equal a + (b - c)
        result1 = subtract(add(a, b), c)
        result2 = add(a, subtract(b, c))
        assert result1 == result2
        
        # Test specific values
        assert subtract(add(10, 5), 3) == 12
        assert add(10, subtract(5, 3)) == 12
    
    def test_subtract_reverses_add(self):
        """Test that subtracting reverses addition."""
        a, b = 10, 5
        assert subtract(add(a, b), b) == a
        assert subtract(add(a, b), a) == b
    
    def test_add_reverses_subtract(self):
        """Test that adding reverses subtraction."""
        a, b = 10, 5
        assert add(subtract(a, b), b) == a
        assert add(b, subtract(a, b)) == a