from morphism import Morphism
from category import Category
from object import Object

class Functor(Morphism):
    """
    
    A class representing a functor from Category Theory. Its a structure-preserving mapping between two categories.
    Functors orberve the following properties:
    1. They map objects to objects and morphisms to morphisms.
    2. They preserve identity morphisms
    3. They preserve composition of morphisms
    
    Definition: https://en.wikipedia.org/wiki/Functor

    Args:
        Morphism (Morphism): A functor is a morphism in the category of categories, so it inherits from the Morphism class.
    """
    def __init__(self, domain_cat: Category, codomain_cat: Category, object_mapping: 'function', morphism_mapping: 'function') -> None:
        """
        
        Initializes a Functor instance with the given domain and codomain categories, as well as the mappings for objects and morphisms.

        Args:
            domain_cat (Category): The category from which the functor maps.
            codomain_cat (Category): The category to which the functor maps.
            object_mapping (func): A function that defines how objects in the domain category are mapped to objects in the codomain category.
            morphism_mapping (func): A function that defines how morphisms in the domain category are mapped to morphisms in the codomain category.
        """
        super().__init__(domain_cat, codomain_cat, is_composed = False)

        self._object_mapping = object_mapping
        self._morphism_mapping = morphism_mapping

    def __str__(self) -> str:
        """
        
        Provides a string representation of the Functor instance, indicating the domain and codomain categories.

        Returns:
            str: A string representation of the Functor instance.
        """
        return f"This is a Functor from {self.domain.name} to {self.codomain.name}"

    def __repr__(self) -> str:
        """
        
        Provides a string representation of the Functor instance, showing the mapping from the domain category to the codomain category.

        Returns:
            str: A string representation of the Functor instance, showing the mapping from the domain category to the codomain category.
        """
        return f"{self.domain.__repr__()} -> {self.codomain.__repr__()}"
    
    def __eq__(self, other: 'Functor') -> bool:
        """
        
        Compares two functors for equality.

        Args:
            other (Functor): The other functor to compare with.

        Returns:
            bool: True if the given functors are equal, False otherwise.
        """
        if isinstance(other, Functor):
            return self.domain == other.domain and self.codomain == other.codomain and self._object_mapping == other._object_mapping and self._morphism_mapping == other._morphism_mapping
        
    def __add__(self, other: 'Functor') -> 'Functor':
        """
        
        A natural way to compose functors using the addition operater.

        Args:
            other (Functor): The other functor to compose with.

        Returns:
            Functor: A new functor that is the composition of the two given functors 
        """
        if not isinstance(other, Functor):
            raise ValueError("You can only add/compose functors")
        else:
            return self.compose(other)

    def fmap(self) -> None:
        """
    
        The map of the Functor applying the defined mappings to the objects and morphisms of the domain category.
        
        """
        new_objects = [self._object_mapping(obj) for obj in self.domain.objects]
        
        new_normal_morphims = [self._morphism_mapping(mor) for mor in self.domain.morphisms if not mor.is_composed]
        
        self.codomain.objects = new_objects
        self.codomain.morphisms = new_normal_morphims
        self.codomain.category_rules()

    def compose(self, other: 'Functor') -> 'Functor':
        """
        
        Composes the two functors, resulting in a new functor that maps from the domain of the first functor to the codomain of the second functor.

        Args:
            other (Functor): The other functor to compose with.

        Returns:
            Composed_Functor (Functor): A new functor that is the composition of the two given functors.
        """
        if not isinstance(other, Functor):
            raise ValueError("Can only compose with another Functor")
        
        if self.codomain != other.domain:
            raise ValueError("The codomain of the first functor must be the same as the domain of the second functor for composition to be defined")
        
        combined_object_mapping = {obj: other._object_mapping[self._object_mapping[obj]] for obj in other.domain.objects}
        combined_morphism_mapping = {mor: other._morphism_mapping[self._morphism_mapping[mor]] for mor in other.domain.morphisms}
        
        return Functor(self.domain, other.codomain, combined_object_mapping, combined_morphism_mapping)