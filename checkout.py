import logging
import pdb

# Set up logging (writes to a file called checkout.log)
logging.basicConfig(
    filename="checkout.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def calculate_total(cart, discount_rate):
    """
    cart: list of item prices
    discount_rate: discount percentage (example: 10 for 10%)
    """

    logging.info("Calculating total price...")
    logging.info(f"Cart items: {cart}")

    total = sum(cart)
    logging.info(f"Total before discount: {total}")

    #  INTENTIONAL BUG:
    # This is the wrong way to calculate percentage discount
    discount = total / discount_rate  

    logging.info(f"Discount calculated (BUGGY): {discount}")

    final_total = total - discount
    logging.info(f"Final total after discount: {final_total}")

    return final_total


def checkout():
    cart = [100, 200, 300]      # item prices
    discount_rate = 20         # 20% discount

    logging.info("Checkout started")

    # Start the debugger here
    pdb.set_trace()

    try:
        total = calculate_total(cart, discount_rate)
        print("Final amount to pay:", total)
    except Exception as e:
        logging.error(f"An error occurred: {e}")
        print("Something went wrong!")


if __name__ == "__main__":
    checkout()
