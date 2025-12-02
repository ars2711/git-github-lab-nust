def greet_user(name="there"):
    """
    Print a greeting message to the user.
    
    Args:
        name: The name of the person to greet (default: "there")
    """
    print(f"Hello, {name}! Welcome!")


if __name__ == "__main__":
    # Example usage
    greet_user("Alice")
    greet_user()