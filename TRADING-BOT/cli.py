import sys
from bot.orders import place_order
from bot.logging_config import setup_logging

setup_logging()

# -----------------------------
# Helper Functions
# -----------------------------
def get_symbol():
    symbol = input("Enter Symbol (e.g., BTCUSDT): ").upper()
    if not symbol:
        print("❌ Symbol cannot be empty")
        return get_symbol()
    return symbol


def get_side():
    side = input("Enter Side (BUY/SELL): ").upper()
    if side not in ["BUY", "SELL"]:
        print("❌ Invalid side. Choose BUY or SELL")
        return get_side()
    return side


def get_order_type():
    order_type = input("Enter Order Type (MARKET/LIMIT): ").upper()
    if order_type not in ["MARKET", "LIMIT"]:
        print("❌ Invalid type. Choose MARKET or LIMIT")
        return get_order_type()
    return order_type


def get_quantity():
    try:
        qty = float(input("Enter Quantity: "))
        if qty <= 0:
            print("❌ Quantity must be positive")
            return get_quantity()
        return qty
    except:
        print("❌ Enter a valid number")
        return get_quantity()


def get_price():
    try:
        price = float(input("Enter Price: "))
        if price <= 0:
            print("❌ Price must be positive")
            return get_price()
        return price
    except:
        print("❌ Enter a valid price")
        return get_price()


# -----------------------------
# Main Menu
# -----------------------------
def main_menu():
    print("\n===== 📊 Trading Bot Menu =====")
    print("1. Place Order")
    print("2. Exit")

    choice = input("Select option: ")

    if choice == "1":
        place_order_flow()
    elif choice == "2":
        print("👋 Exiting...")
        sys.exit()
    else:
        print("❌ Invalid choice")
        main_menu()


# -----------------------------
# Order Flow
# -----------------------------
def place_order_flow():
    print("\n--- Place New Order ---")

    symbol = get_symbol()
    side = get_side()
    order_type = get_order_type()
    quantity = get_quantity()

    price = None
    if order_type == "LIMIT":
        price = get_price()

    print("\n📌 Order Summary:")
    print(f"Symbol   : {symbol}")
    print(f"Side     : {side}")
    print(f"Type     : {order_type}")
    print(f"Quantity : {quantity}")
    if price:
        print(f"Price    : {price}")

    confirm = input("\nConfirm order? (y/n): ").lower()
    if confirm != "y":
        print("❌ Order cancelled")
        return main_menu()

    try:
        order = place_order(symbol, side, order_type, quantity, price)

        print("\n✅ Order Placed Successfully!")
        print(f"Order ID     : {order.get('orderId')}")
        print(f"Status       : {order.get('status')}")
        print(f"Executed Qty : {order.get('executedQty')}")

    except Exception as e:
        print("\n❌ Order Failed!")
        print(f"Error: {str(e)}")

    input("\nPress Enter to return to menu...")
    main_menu()


# -----------------------------
# Start Program
# -----------------------------
if __name__ == "__main__":
    main_menu()