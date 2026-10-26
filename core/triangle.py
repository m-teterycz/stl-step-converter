from core import geometry_math
import numpy

class Triangle:
    __slots__ = ['vertices', 'neighbours', 'edges', 'edge1', 'edge2', 'normal']
    def __init__(self, vertices, data):
        self.vertices = vertices
        self.neighbours = []
        self.edges = []


        self.edge1 = geometry_math.vector(index_to_data(self.vertices[0], data), index_to_data(self.vertices[1], data))
        self.edge2 = geometry_math.vector(index_to_data(self.vertices[0], data), index_to_data(self.vertices[2], data))
        self.normal = tuple(geometry_math.normalize(geometry_math.cross_product(self.edge1, self.edge2)))

        self.small_large_vertex(data)

        del self.edge1
        del self.edge2

        self.get_edges()

    def get_edges(self):
        for i in range(3):
            for j in range(i + 1, 3):
                if self.vertices[i] < self.vertices[j]:
                    self.edges.append((self.vertices[i],self.vertices[j]))
                else:
                    self.edges.append((self.vertices[j],self.vertices[i]))

        self.edges = tuple(self.edges)

    def small_large_vertex(self, data): # Orders all vertices to allow for easy duplicate edge detection later in faces.py
            if self.vertices[0] < self.vertices[1]:
                self.edge1 = geometry_math.vector(index_to_data(self.vertices[0], data), index_to_data(self.vertices[1], data))
            else:
                self.edge1 = self.edge1 = geometry_math.vector(index_to_data(self.vertices[1], data), index_to_data(self.vertices[0], data))
            
            if self.vertices[0] < self.vertices[2]:
                self.edge2 = geometry_math.vector(index_to_data(self.vertices[0], data), index_to_data(self.vertices[2], data))
            else:
                self.edge2 = geometry_math.vector(index_to_data(self.vertices[2], data), index_to_data(self.vertices[0], data))


def vertex_to_index_mapping(data):
    vertex_to_index = {}
    index = 0
    length = len(data)
    for i in range(0, length, 9):
        vertices = data[i:i + 9]
        for j in range(0,len(vertices),3):
            vertex = tuple(vertices[j: j + 3])
            if vertex not in vertex_to_index:
                vertex_to_index[vertex] = index
            index += 1

    return vertex_to_index

def create_triangles(data, vertex_to_index):
    triangles = []
    
    for i in range(0, len(data), 9):
        v1 = tuple(data[i:i + 3])
        v2 = tuple(data[i + 3:i + 6])
        v3 = tuple(data[i + 6:i + 9])
        vertices = (vertex_to_index[v1], vertex_to_index[v2], vertex_to_index[v3])

        triangle = Triangle(vertices, data)
        triangles.append(triangle)

    return triangles

def index_to_data(index, data):
    return data[index * 3: index * 3 + 3]