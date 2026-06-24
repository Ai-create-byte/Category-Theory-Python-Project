import networkx as nx
import matplotlib.pyplot as plt 

from object import Object
from morphism import Morphism
from category import Category
from functor import Functor
from graph_drawer import GraphDrawer
from person import Person
from relationship import Relationship

def obj_map(obj: Object) -> Object:
  """
  
  Specifies the mapping of a functor on objects.
  
  Exp: Given an object "a" in category C, the functor F maps it into and object "ID_a" in category D.

  Args:
      obj (Object): The object to be mapped.

  Returns:
      ID_obj (Object): The mapped object in the codomain category.
  """
  return Object(f"ID_{obj.name}")

def morphism_map(morphism: Morphism) -> Morphism:
  """
  
  Specifies the mapping of a functor on morphisms.
  
  Exp: Given a morphism a -> b in category C, the functor F maps it to a morphism ID_a -> ID_b in category D.

  Args:
      morphism (Morphism): The morphism to be mapped.

  Returns:
      mapped_morphism (Morphism): The morphism in the codomain category that corresponds to the input morphism under the functor mapping.
  """
  return Morphism(obj_map(morphism.domain), obj_map(morphism.codomain))

def build_social_category(name: str, people: list) -> Category:
  """
  
  Builds a social category using the people as objects and their family relationships as morphisms.

  Args:
      name (str): The name of the category.
      people (list): A list of Person instances representing the objects in the category.

  Returns:
      Category: A Category where objects are people and morphisms are family relationships between them.
  """
  social_cat = Category(name, objects = people, morphisms=[])
  
  for person in people:
    for relative in person._family:
      rel = Relationship(person, relative, relationship_type = "family")
      social_cat.add_morphism(rel)
  
  social_cat.category_rules()
      
  return social_cat
  
          
if __name__ == "__main__":
  child = Person("Child Smith")
  father = Person("Father Smith")
  grandfather = Person("Grandfather Smith")
  mother = Person("Mother Smith")
  
  child.update_family([father, mother])
  father.update_family([child, grandfather])
  mother.update_family([child])
  grandfather.update_family([father])
  
  people = [child, father, mother, grandfather]
  
  social_category = build_social_category("Smith Family", people)
  
  print(social_category.morphisms)
    
  social_category.category_rules()

  print(social_category.morphisms)
  
  G = GraphDrawer(social_category)
  G.draw()
  

    
    