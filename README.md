# Shopping System

An interactive shopping system developed in Python that allows you to record products, quantities, and prices, with automatic total calculation.

## Description

The application provides a console interface for:
- Registering products with quantity and price
- Automatically calculating the total for each purchase
- Maintaining a history of all purchases made
- Viewing a detailed summary when finished
- Validating user input

## Project Structure

```
shopping_system/
├── functions.py       # Main shopping system logic
├── main.py           # Application entry point
└── README.md         # This file
```

### **functions.py**
Contains the `shopping_sytems()` function that implements all the system logic:

- **User Input**: Requests product, quantity, and price
- **Validation**: Verifies that quantity and price are valid numbers
- **Storage**: Saves each purchase in a dictionary with the following structure:
  ```python
  {
      "product": str,
      "quantity": int,
      "price": float,
      "total": float
  }
  ```
- **History**: Maintains a list of all purchases
- **Final Summary**: Displays details of each product and cumulative total

### **main.py**
Main file (currently with minimal content).

## How to Use

1. Run the application:
   ```bash
   python3 functions.py
   ```

2. Follow the on-screen instructions:
   - Enter the product name
   - Enter quantity (number)
   - Enter price (decimal number)
   - Answer if you want to add another product (yes/no)

3. When finished, the complete history and purchase total are displayed

## Application Flow

```
Start
  ↓
Input: Product, Quantity, Price
  ↓
Validate input (try-except for numbers)
  ↓
Save to history
  ↓
Add another product?
  ├─ yes → Go back to step 2
  └─ no → Show summary and finish
```

## Notes and Suggested Improvements

### Bugs Detected:
1. **Function name typo**: `shopping_sytems()` → should be `shopping_systems()`
2. **Empty line 43**: `print` without parentheses (doesn't work in Python 3)
3. **Redundant logic**: The message "Please write yes or no in minuscules" is unnecessary (already validated)
4. **Indentation**: The history loop is incorrectly indented (inside the else block)

### Recommended Improvements:
- Refactor control flow (else logic is poorly structured)
- Integrate `main.py` as the main entry point
- Add more robust exception handling
- Allow additional operations (edit, delete products)
- Save history to a file (JSON or CSV)

## Requirements

- Python 3.6+
- No external dependencies required

## Execution Example

```
-------------------------------
Welcome to the shopping system!
-------------------------------
Product: Apple
Quantity: 5
Price: 2.5
Do you want to add another product? (yes or no): yes
Product: Banana
Quantity: 3
Price: 1.8
Do you want to add another product? (yes or no): no

Purchase history:
-------------------
- Product: Apple
- Quantity: 5
- Price: 2.5
- Total: 12.5
------------------
- Product: Banana
- Quantity: 3
- Price: 1.8
- Total: 5.4
------------------
Thank you for your use of the shopping system, have a nice day!

Total of all purchases: 17.9
```

---

**Author**: aleejmnez  
**Last Update**: March 2026


![flowchart](images/Diagrama_sin_título.drawio.png)
