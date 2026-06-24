class Object:
    """
    This class represents an Object in Category Theory.
    """
    def __init__(self, name):
        """
        
        Initializes an Object with a given name.

        Args:
            name (str): The name of the Object.
        """
        self.name = name

    def __str__(self):
        """
        
        String representation of the Object.

        Returns:
            str: The string representation of the Object.
        """
        return f"This is an Object called {self.name}"

    def __repr__(self) -> str:
        """
        
        A short representation of the Object.

        Returns:
            str: Representation of the object
        """
        return f"{self.name}"

    def __eq__(self, other):
        """
        
        Checks if two Objects are equal based on their names.

        Args:
            other (Object): The other Object to compare with.

        Returns:
            bool: True if the names of the Objects are the same, False otherwise.
        """
        if isinstance(other, Object):
            return self.name == other.name
        return False