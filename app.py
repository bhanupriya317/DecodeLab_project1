import datetime

# --- KNOWLEDGE BASE & PRICING ---
MENU = {
    "margherita": 10.0,
    "pepperoni": 12.0,
    "veggie": 11.0,
    "bbq chicken": 13.0,
    "paneer tikka": 12.5,
    "hawaiian": 13.5
}

SIZES = {
    "small": 1.0,      # Base price
    "medium": 1.25,    # +25%
    "large": 1.5       # +50%
}

TOPPINGS = {
    "extra cheese": 1.5,
    "mushrooms": 1.0,
    "olives": 1.0,
    "jalapenos": 1.0,
    "none": 0.0
}

DRINKS = {
    "coke": 2.5,
    "sprite": 2.5,
    "iced tea": 2.0,
    "water": 1.0,
    "none": 0.0
}

# Global history tracker to store past orders during the session
order_history = []

def log_interaction(user_input, bot_response):
    """Audit Logging: Saves conversation history with timestamps"""
    with open("chat_log.txt", "a") as file:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{timestamp}] USER: {user_input}\n")
        file.write(f"[{timestamp}] BOT:  {bot_response}\n\n")

def pizza_ordering_bot():
    print("===========================================")
    print("   Welcome to DecodeLabs Pizzeria Bot!     ")
    print("===========================================")
    print("Type 'menu' for options, 'deals' for offers, 'order' to start, or 'exit' to leave.\n")

    state = "IDLE"
    current_order = {
        "pizza": None,
        "size": None,
        "topping": "none",
        "drink": "none",
        "deal": None,
        "price": 0.0
    }

    # Continuous loop (Heartbeat)[cite: 1]
    while True:
        raw_input = input("You: ")
        
        # Input Sanitization[cite: 1]
        user_input = raw_input.lower().strip()

        # Global Exit Command[cite: 1]
        if user_input in ["exit", "quit", "bye"]:
            reply = "Thank you for visiting DecodeLabs Pizzeria! Have a great day!"
            print(f"Bot: {reply}")
            log_interaction(raw_input, reply)
            break

        if not user_input:
            continue

        reply = ""

        # State Machine Logic
        if state == "IDLE":
            if "menu" in user_input:
                reply = (
                    "📋 --- MENU & PRICES ---\n"
                    "  Pizzas: Margherita ($10), Pepperoni ($12), Veggie ($11), BBQ Chicken ($13), Paneer Tikka ($12.5), Hawaiian ($13.5)\n"
                    "  Sizes: Small, Medium (+25%), Large (+50%)\n"
                    "  Toppings ($1-$1.5): Extra Cheese, Mushrooms, Olives, Jalapenos\n"
                    "  Drinks ($1-$2.5): Coke, Sprite, Iced Tea, Water\n"
                    "Type 'order' or select a deal to build your meal!"
                )
            
            elif "deal" in user_input:
                reply = (
                    "🔥 Today's Special Deals:\n"
                    "  1. Combo: Get any Medium Pizza + Drink + Extra Cheese for 15% off!\n"
                    "  2. Family: Get 2 Large Pizzas + 2 Free Drinks for $30.00!\n"
                    "Type 'combo' or 'family' to select a deal, or 'order' for a custom pizza."
                )

            elif "combo" in user_input:
                current_order["deal"] = "Combo Deal (15% Off)"
                state = "CHOOSING_PIZZA"
                reply = "Great choice! Which pizza would you like for your Combo? (e.g., Margherita, Pepperoni, Veggie, BBQ Chicken, Paneer Tikka, Hawaiian)"

            elif "family" in user_input:
                current_order["deal"] = "Family Deal"
                current_order["pizza"] = "2x Large Pizzas"
                current_order["size"] = "large"
                current_order["price"] = 30.00
                state = "CONFIRMATION"
                reply = (
                    "--- ORDER SUMMARY (FAMILY DEAL) ---\n"
                    "• 2x Large Pizzas + 2 Free Drinks\n"
                    "• Total Amount: $30.00\n"
                    "------------------------------------\n"
                    "Type 'yes' to place the order, or 'cancel' to abort."
                )

            elif "history" in user_input or "past orders" in user_input:
                if order_history:
                    reply = "📜 Your Past Orders:\n" + "\n".join([f"  - {item}" for item in order_history])
                else:
                    reply = "You haven't placed any orders in this session yet!"

            elif "hours" in user_input or "open" in user_input:
                reply = "We are open daily from 11:00 AM to 10:00 PM!"

            elif "order" in user_input:
                state = "CHOOSING_PIZZA"
                reply = "Great! Which pizza would you like? (Margherita, Pepperoni, Veggie, BBQ Chicken, Paneer Tikka, or Hawaiian)"

            else:
                reply = "I'm not sure I understand. Ask for 'menu', 'deals', 'hours', 'history', or type 'order'!"

        elif state == "CHOOSING_PIZZA":
            if user_input in MENU:
                current_order["pizza"] = user_input
                state = "CHOOSING_SIZE"
                reply = f"Awesome! What size would you like for your {user_input.title()}? (Small, Medium, Large)"
            else:
                reply = f"Sorry, '{user_input}' isn't on our menu. Please pick: Margherita, Pepperoni, Veggie, BBQ Chicken, Paneer Tikka, or Hawaiian."

        elif state == "CHOOSING_SIZE":
            if user_input in SIZES:
                current_order["size"] = user_input
                state = "CHOOSING_TOPPING"
                reply = "Would you like an extra topping? (Extra Cheese, Mushrooms, Olives, Jalapenos, or None)"
            else:
                reply = "Invalid size. Please choose between Small, Medium, or Large."

        elif state == "CHOOSING_TOPPING":
            if user_input in TOPPINGS:
                current_order["topping"] = user_input
                state = "CHOOSING_DRINK"
                reply = "Would you like a drink? (Coke, Sprite, Iced Tea, Water, or None)"
            else:
                reply = "Please pick a valid topping: Extra Cheese, Mushrooms, Olives, Jalapenos, or None."

        elif state == "CHOOSING_DRINK":
            if user_input in DRINKS:
                current_order["drink"] = user_input
                
                # Price calculation logic
                base_price = MENU[current_order["pizza"]] * SIZES[current_order["size"]]
                topping_price = TOPPINGS[current_order["topping"]]
                drink_price = DRINKS[user_input]
                total = base_price + topping_price + drink_price

                # Apply 15% discount if Combo deal was selected
                if current_order["deal"] == "Combo Deal (15% Off)":
                    total *= 0.85

                current_order["price"] = total

                state = "CONFIRMATION"
                deal_info = f" ({current_order['deal']})" if current_order["deal"] else ""
                reply = (
                    f"--- ORDER SUMMARY{deal_info} ---\n"
                    f"• Pizza: {current_order['size'].title()} {current_order['pizza'].title()}\n"
                    f"• Topping: {current_order['topping'].title()}\n"
                    f"• Drink: {current_order['drink'].title()}\n"
                    f"-----------------------------\n"
                    f"Total Amount: ${total:.2f}\n\n"
                    f"Type 'yes' to place the order, or 'cancel' to abort."
                )
            else:
                reply = "Please pick a valid drink: Coke, Sprite, Iced Tea, Water, or None."

        elif state == "CONFIRMATION":
            if user_input in ["yes", "confirm"]:
                summary_text = f"{current_order['pizza'].title()} (${current_order['price']:.2f})"
                order_history.append(summary_text)

                reply = f"🎉 Order placed successfully! Total charged: ${current_order['price']:.2f}. Your meal will be ready in 20 minutes!"
                
                # Reset state
                state = "IDLE"
                current_order = {"pizza": None, "size": None, "topping": "none", "drink": "none", "deal": None, "price": 0.0}

            elif user_input in ["no", "cancel"]:
                reply = "Order cancelled. Returning to main menu. How else can I help you?"
                state = "IDLE"
                current_order = {"pizza": None, "size": None, "topping": "none", "drink": "none", "deal": None, "price": 0.0}

            else:
                reply = "Please respond with 'yes' to confirm or 'cancel' to abort your order."

        print(f"Bot: {reply}\n")
        log_interaction(raw_input, reply)

if __name__ == "__main__":
    pizza_ordering_bot()