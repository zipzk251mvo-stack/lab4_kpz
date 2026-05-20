class SupportHandler:
    def __init__(self, next_handler=None):
        self.next_handler = next_handler

    def handle(self, choice):
        if self.next_handler:
            return self.next_handler.handle(choice)
        return False


class Level1Support(SupportHandler):
    def handle(self, choice):
        if choice == "1":
            print("Level 1 Support: Checking your internet cable... Done!")
            return True
        return super().handle(choice)


class Level2Support(SupportHandler):
    def handle(self, choice):
        if choice == "2":
            print("Level 2 Support: Resetting your router configuration... Done!")
            return True
        return super().handle(choice)


class Level3Support(SupportHandler):
    def handle(self, choice):
        if choice == "3":
            print("Level 3 Support: Updating your billing and tariff plan... Done!")
            return True
        return super().handle(choice)


class Level4Support(SupportHandler):
    def handle(self, choice):
        if choice == "4":
            print("Level 4 Support: Connecting to senior network engineer... Done!")
            return True
        return super().handle(choice)


if __name__ == "__main__":
    handler_chain = Level1Support(Level2Support(Level3Support(Level4Support())))

    while True:
        print("\n--- Welcome to Support Menu ---")
        print("1. Internet connection issues")
        print("2. Router configuration")
        print("3. Billing and Tariffs")
        print("4. Hard technical issues")
        print("5. Exit")

        user_choice = input("Select an option: ")

        if user_choice == "5":
            break

        is_handled = handler_chain.handle(user_choice)
        if not is_handled:
            print("Invalid option or issue not resolved. Restarting menu...")