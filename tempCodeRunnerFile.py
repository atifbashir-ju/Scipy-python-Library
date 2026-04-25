import numpy as np
from scipy.sparse.csgraph import bellman_ford
from scipy.sparse import csr_matrix
Atif = np.array([[0, 1, 2], [1, 0, 0], [2, 0, 0]])

Atifne = csr_matrix(Atif)
print( bellman_ford (Atifne, return_predecessors = True))
