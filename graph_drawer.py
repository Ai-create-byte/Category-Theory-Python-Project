from category import Category
from morphism import Morphism
from object import Object
import networkx as nx
import matplotlib.pyplot as plt


class GraphDrawer:
    """
    A class responsible for drawing a category as a directed graph using the NetworkX library.
    """
    def __init__(self, category: Category) -> None:
        """
        
        Initializes the GraphDrawer with a given category.

        Args:
            category (Category): The category to be drawn as a graph.
        """
        self._category = category
        
    def __str__(self) -> str:
        """
        
        Provides a representation of the GraphDrawer instance, indicating the drawn category.

        Returns:
            str: A string representation of the GraphDrawer instance.
        """
        return f"This is a GraphDrawer for the category {self._category.name}"
        
    def draw(self) -> None:
        """
        
        Draws the category as a directed graph.
        
        """
        G = nx.DiGraph()

        G.add_nodes_from(map(lambda x: x.name, self._category.objects))
        
        for morphism in self._category.morphisms:
            r_type = "identity"
            if hasattr(morphism, 'relationship_type'):
                r_type = morphism.relationship_type
                
            is_comp = False
            if hasattr(morphism, "is_composed"):
                is_comp = morphism.is_composed
            elif r_type == "connected":
                is_comp = True
            
            G.add_edge(morphism.domain.name, morphism.codomain.name, relationship_type = r_type, is_composed = is_comp)
        
        direct_edges = [(u, v) for u, v, d in G.edges(data = True) if not d['is_composed'] and u != v]
        composed_edges = [(u, v) for u, v, d in G.edges(data = True) if d['is_composed'] and u != v]
        identity_edges = [(u, v) for u, v, d in G.edges(data = True) if u == v]
        #edge_labels = {(u, v): d['relationship_type'] for u, v, d in G.edges(data = True)}

        pos = nx.layout.kamada_kawai_layout(G)

        plt.figure(figsize= (10,6))
    
        nx.draw_networkx_nodes(G, pos, node_size=500)
        nx.draw(G, pos, edgelist = direct_edges, edge_color = 'blue', width = 2, arrowsize = 20, connectionstyle = "arc3, rad = 0.15")
        nx.draw(G, pos, edgelist = composed_edges, edge_color = 'red', width = 2, style = 'dashed',
                connectionstyle = "arc3, rad = 0.3", arrowsize = 20)
        nx.draw(G, pos, edgelist = identity_edges, edge_color = 'green', width = 1, style = 'dotted', arrowsize = 30, connectionstyle = "arc3, rad = 0.8")
        nx.draw_networkx_labels(G, pos)
        #nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_color = 'gray', font_size = 10, label_pos= 0.3)

        plt.axis('off')
        plt.show()