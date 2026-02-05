# E-COMMERCE CHECKOUT (DEBUGGING & LOGGING)

A Python program that simulates a simple e-commerce checkout. Intentionally introduce a bug in the discount calculation, then use the built-in debugger (pdb) to step through the code and identify the issue. Add logging statements at key points to record cart totals, discounts applied, and errors encountered.

## FEATURES

- Simulates a simple shopping cart checkout.
- Calculates total price of items.
- Applies a discount (with an intentional bug).
- Uses pdb to step through code line by line.
- Uses logging to record: Cart totals, Discounts applied, Errors encountered
- Saves logs to a file (checkout.log).


## HOW TO RUN IT
- Make sure Python 3 is installed: python --version
- Clone this repository: git clone https://github.com/Abuskimyman/e-commerce-checkout-with-bug.git
- Move into the project folder: "cd ecommerce-checkout-debugger"
- Run the program: python checkout.py

## HOW TO DEBUG WITH pdb
- When the program runs, it will pause and show: (pdb)
- You can use these commands:
## Essential pdb Commands

| Command | shortcut | Description |
|---------|----------|-------------|
| `next` | `n` | Execute next line (don't enter functions) |
| `step` | `s` | Step into function |
| `print` | `p` | Print variable value |
| `continue` | `c` | Continue execution until next breakpoint |
| `quit` | `q` | Quit debugger |

### Step 1: Check variables
- (Pdb) p cart
- (Pdb) p discount_rate
### Step 2: Step into the function
- (Pdb) s
### Step 3:Go line by line
- (Pdb) n 
- (Pdb) p total
- (Pdb) n 
- (Pdb) p discount

You will see something like:
- "discount = 30"
  
But 20% of 600 should be 120 ❌
This shows the bug is here:
-  "discount = total / discount_rate"

### Example Log File (checkout.log)
- 2026-02-05 15:10:20 - INFO - Checkout started
- 2026-02-05 15:10:20 - INFO - Cart items: [100, 200, 300]
- 2026-02-05 15:10:20 - INFO - Total before discount: 600
- 2026-02-05 15:10:20 - INFO - Discount calculated (BUGGY): 30
- 2026-02-05 15:10:20 - INFO - Final total after discount: 570

## REUIRED LIBRARIES
- Python 3.x (standard library only).
