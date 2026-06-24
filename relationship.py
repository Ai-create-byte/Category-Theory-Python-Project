from morphism import Morphism
from object import Object

class Relationship(Morphism):
    """
        
    A class representing a relationship between two people.

    """
    def __init__(self, person_a: Object, person_b: Object, relationship_type: str) -> None:
        """
        
        Initializes a Relationship instance with the given people and the type of relationship.

        Args:
            person_a (Object): The first person in the relationship.
            person_b (Object): The second person in the relationship
            relationship_type (str): A string describing the type of relationship (e.g., "friend", "colleague", "family").
        """
        super().__init__(person_a, person_b)
        self.relationship_type = relationship_type
        
    def __str__(self) -> str:
        """
        
        Provides a string representation of the Relationship instance, indicating the type of relationship and the people involved.

        Returns:
            str: A string representation of the Relationship instance, showing the type of relationship and the people involved.
        """
        return f"{self.domain} is a {self.relationship_type} of {self.codomain}"
    
    def __repr__(self):
        """
        
        Provides a short representation of the Relationship instance, showing the type of relationship and the people involved.

        Returns:
            str: A short representation of the Relationship instance, showing the type of relationship and the people involved.
        """
        return super().__repr__() + f" ({self.relationship_type})"
    
    def __eq__(self, other: 'Relationship') -> bool:
        """
        
        Compares two Relationship instances for equality based on their domain, codomain, and relationship type.

        Args:
            other (Relationship): The other Relationship instance to compare with.

        Returns:
            bool: True if the given Relationship instances are equal, False otherwise.
        """
        if isinstance(other, Relationship):
            return self.domain == other.domain and self.codomain == other.codomain and self.relationship_type == other.relationship_type
        return False

        
    def compose(self, other: 'Relationship') -> 'Relationship':
        """
        
        Overwriting the compose method to combine two relationships, to get the type "connected".

        Args:
            other (Relationship): The other relationship to compose with.

        Returns:
            Relationship: A new Relationship with the tag "connected".
        """
        if self.codomain == other.domain:
            
            if self.relationship_type == "identity":
                return other
            if other.relationship_type == "identity":
                return self
            
            res = Relationship(self.domain, other.codomain, relationship_type = "connected")
            res.is_composed = True
            return res
        else:
            raise ValueError("Cannot compose relationships: codomain of the first relationship does not match the domain of the second relationship.")