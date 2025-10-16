import static org.junit.jupiter.api.Assertions.assertEquals;
import org.junit.jupiter.api.Test;

// Calculator class to be tested
class Calculator {
    public int add(int a, int b) {
        return a + b;
    }
}

public class rhpkhyew {
    
    @Test
    public void testAdd() {
        Calculator calculator = new Calculator();
        
        // Test positive numbers
        assertEquals(5, calculator.add(2, 3));
        
        // Test negative numbers
        assertEquals(-1, calculator.add(-4, 3));
        
        // Test zero
        assertEquals(7, calculator.add(7, 0));
        assertEquals(3, calculator.add(0, 3));
        
        // Test both negative
        assertEquals(-8, calculator.add(-3, -5));
        
        // Test large numbers
        assertEquals(1000000, calculator.add(500000, 500000));
    }
}