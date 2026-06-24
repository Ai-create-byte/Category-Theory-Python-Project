from object import Object

class Morphism:
    """
    A class representing a morphism from Category Theory. A morphism is a structure-preserving map between two objects in a category.
    Following the rules of a morphism:
    1. Each morphism has a domain and a codomain, which are objects in the category.
    2. Morphisms can be composed if the codomain of one morphism matches the domain of another morphism.
    3. There is an identity morphism for each object, which maps the object to itself and serves as a neutral element for composition.
    4. The composition of morphisms is associative, meaning that the order of composition does not affect the result.
    
    Definition: https://en.wikipedia.org/wiki/Morphism

    """
    def __init__(self, domain: Object, codomain: Object, is_composed = False) -> None:
        """
        
        Initializes a Morphism instance given a domain and a codomain, which are objects in the category. 
        The is_composed flag indicates whether the morphism is a composition of other morphisms.

        Args:
            domain (Object): The domain of the morphism.
            codomain (Object): The codomain of the morphism.
            is_composed (bool): A flag indicating whether the morphism is a composition of other morphisms. Defaults to False.
        """
        self.__domain = domain
        self.__codomain = codomain
        self.is_composed = is_composed

    def __str__(self) -> str:
        """
        
        Provides a string representation of the Morphism instance, indicating the domain and codomain objects.

        Returns:
            str: A string representation of the Morphism instance, showing the domain and codomain objects.
        """
        return f"This is a Morphism from {self.__domain} to {self.__codomain}"

    def __repr__(self) -> str:
        """
        
        Provides a string representation of the Morphism instance, showing the mapping from the domain object to the codomain object.

        Returns:
            str: A string representation of the Morphism instance, showing the mapping from the domain object to the codomain object.
        """
        return f"{self.__domain.name} -> {self.__codomain.name}"

    @property
    def domain(self) -> Object:
        """
        
        Returns the domain of the morphism.

        Returns:
            Object: The domain object of the morphism.
        """
        return self.__domain

    @property
    def codomain(self) -> Object:
        """
        
        Returns the codomain of the morphism.

        Returns:
            Object: The codomain object of the morphism.
        """
        return self.__codomain

    @domain.setter
    def domain(self, new_domain: Object) -> None:
        """
        
        Sets a new domain for the morphism.

        Args:
            new_domain (Object): The new domain object to be set for the morphism.
        """
        self.__domain = new_domain

    @codomain.setter
    def codomain(self, new_codomain: Object) -> None:
        """
        
        Sets a new codomain for the morphism.

        Args:
            new_codomain (Object): The new codomain object to be set for the morphism.
        """
        self.__codomain = new_codomain

    def compose(self, other: 'Morphism') -> 'Morphism':
        """
        
        Composes the current morphism with another morphism if the codomain of the current morphism matches the domain of the other morphism.

        Args:
            other (Morphism): The other morphism to be composed with the current morphism.

        Returns:
            Morphism: A new composed Morphism instance.
        """
        if self.__codomain == other.__domain:
            return Morphism(self.__domain, other.__codomain, is_composed = True)
        else:
            raise ValueError("The codomain of the first morphism must be the same as the domain of the second morphism for composition to be defined")

    def __eq__(self, other: 'Morphism') -> bool:
        """
        
        Compares the current morphism with another morphism for equality.

        Args:
            other (Morphism): The other morphism to compare with the current morphism.

        Returns:
            bool: True if the morphisms have the same domain and codomain, False otherwise.
        """
        if isinstance(other, Morphism):
            return self.__domain == other.__domain and self.__codomain == other.__codomain
        return False
    
    def __add__(self, other: 'Morphism') -> 'Morphism':
        """
        
        A natural way to compose morphisms using the addition operator.

        Args:
            other (Morphism): The other morphism to compose with the current morphism.

        Returns:
            Morphism: A new Morphism instance that is the composition of the current morphism and the other morphism.
        """
        if not isinstance(other, Morphism):
            raise ValueError("You can only add/compose morphisms")
        else:
            return self.compose(other)