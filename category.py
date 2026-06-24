from morphism import Morphism
from object import Object 
from relationship import Relationship

class Category:
    """
    A class representing a category from Category Theory. A category consists of objects and morphisms between those objects, following specific rules.
    The rules of a category are:
    1. For every object, there is an identity morphism that maps the object to itself.
    2. Morphisms can be composed, and the composition of morphisms is associative.
    3. The identity morphism acts as a neutral element for composition, meaning that composing any morphism with the identity morphism (on either side) results in the original morphism.
    
    Definition: https://en.wikipedia.org/wiki/Category_(mathematics)
    
    """ 
    def __init__(self, name: str, objects = None, morphisms = None) -> None:
        """
        
        Initializes a Category instance with the given name, objects, and morphisms. If no objects or morphisms are provided, they are initialized as empty lists.

        Args:
            name (str): The name of the category.
            objects (list, optional): A list of objects in the category. Defaults to None, which initializes it as an empty list.
            morphisms (list, optional): A list of morphisms in the category. Defaults to None, which initializes it as an empty list.
        """
        self.name = name
        self.__objects = objects
        self.__morphisms = morphisms
        self.category_rules()

    def __str__(self) -> str:
        """
        
        Provides a string representation of the Category instance, indicating its name, objects, and morphisms.

        Returns:
            str: A string representation of the Category instance, showing its name, objects, and morphisms.
        """
        return f"This is a Category {self.name} with objects {self.__objects} and morphisms {self.__morphisms}"

    def __repr__(self) -> str:
        """
        
        Provides a concise string representation of the Category instance, showing its name, objects, and morphisms in a more compact format.

        Returns:
            str: A string representation of the Category instance, showing its name, objects, and morphisms in a concise format.
        """
        return f"Category {self.name} ({self.__objects}, {self.__morphisms})"

    @property
    def objects(self) -> list:
        """
        
        Returns the list of objects in the category.

        Returns:
            objects (list): A list of objects in the category.
        """
        return self.__objects

    @property
    def morphisms(self) -> list:
        """
        
        Returns the list of morphisms in the category.

        Returns:
            morphisms (list): A list of morphisms in the category.
        """
        return self.__morphisms

    @objects.setter
    def objects(self, new_objects) -> None:
        """
        
        A setter method for updating the list of objects in the category.

        Args:
            new_objects (list): A new list of objects to replace the existing list of objects in the category.
        """
        self.__objects = new_objects

    @morphisms.setter
    def morphisms(self, new_morphisms) -> None:
        """
        
        A setter method for updating the list of morphisms in the category.

        Args:
            new_morphisms (list): A new list of morphisms to replace the existing list of morphisms in the category.
        """
        self.__morphisms = new_morphisms

    def add_object(self, new_object: Object) -> None:
        """
        
        Adding a new object to the category.

        Args:
            new_object (Object): The new object to be added to the category.
        """
        self.__objects.append(new_object)
        self.category_rules()

    def add_morphism(self, morphism: Morphism) -> None:
        """
        
        Adding a new morphism to the category.

        Args:
            morphism (Morphism): The new morphism to be added to the category.
        """
        self.__morphisms.append(morphism)
        self.category_rules()

    def __eq__(self, other: 'Category') -> bool:
        """
        
        Compares two Category instances for equality based on their objects and morphisms.

        Args:
            other (Category): The other Category instance to compare with.

        Returns:
            bool: True if the given Categories are equal (i.e., they have the same objects and morphisms), False otherwise.
        """
        if isinstance(other, Category):
            return self.__objects == other.__objects and self.__morphisms == other.__morphisms
        return False
    
    def __gt__(self, other: 'Category') -> bool:
        """
        
        Compares the size of two Category instances based on the number of objects and morphisms.

        Args:
            other (Category): The other Category instance to compare with.

        Returns:
            bool: True if the current Category instance has more objects and morphisms than the other Category instance, False otherwise.
        """
        if isinstance(other, Category):
            return len(self.__objects) > len(other.__objects) and len(self.__morphisms) > len(other.__morphisms)
        else:
            raise ValueError("Can only compare with another Category")
 
    def category_rules(self) -> None:
        """
        
        Ensures that the category follows the rules of category theory.
        This is done by adding identity morphism and composed morphisms to the category if they are not already present.
        
        """
        
        for obj in self.__objects:
            found_id = False
            for m in self.__morphisms:
                if m.domain == obj and m.codomain == obj:
                    if isinstance(m, Relationship) and m.relationship_type == "identity":
                        found_id = True
                        break
            if not found_id:
                new_id = Relationship(obj, obj, relationship_type = "identity")
                new_id.is_composed = False
                self.__morphisms.append(new_id)
                
            
        found_new = True
        while found_new:
            found_new = False
            to_add = []
            
            curr_morphisms = list(self.__morphisms)
            for f in curr_morphisms:
                for g in curr_morphisms:
                    if f.codomain == g.domain:
                        composed = f.compose(g)
                        
                        exists = False
                        for m in (self.__morphisms + to_add):
                            if m == composed:
                                exists = True
                                break
                        if not exists:
                            to_add.append(composed)
                            found_new = True
            
            if to_add:
                self.__morphisms.extend(to_add)