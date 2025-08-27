def shutdown(command):
    """
    Simulates a system shutdown based on the command provided.
    
    Args:
        command (str): The shutdown command. Expected values: 'yes', 'no'
    
    Returns:
        str: Message indicating the result of the command.
    """
    if command.lower() == 'yes' or 'Yes':
        return "Shutting down the system..."
    elif command.lower() == 'no' or 'No':
        return "Shutdown aborted."
    else:
        return "Invalid command. Please enter 'yes' or 'no'."
    
user_input = input("Do you want to shut down the system? (yes/no): ")
print(shutdown(user_input))