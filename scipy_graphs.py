import numpy as np
from scipy.sparse.csgraph import connected_components
from scipy.sparse import csr_matrix
Atif = np.array([[0, 1, 2], [1, 0, 0], [2, 0, 0]])

Atifne = csr_matrix(Atif)
print(connected_components(Atifne))

#dijkstra method: 
import numpy as np
from scipy.sparse.csgraph import dijkstra
from scipy.sparse import csr_matrix
Atif = np.array([[0, 1, 2], [1, 0, 0], [2, 0, 0]])
Atifne = csr_matrix(Atif)
print(dijkstra(Atifne, return_predecessors=True, indices = 0))


#floyd Warshall() method:
import numpy as np
from scipy.sparse.csgraph import floyd_warshall
from scipy.sparse import csr_matrix
Atif = np.array([[0, 1, 2], [1, 0, 0], [2, 0, 0]])

Atifne = csr_matrix(Atif)
print(floyd_warshall(Atifne, return_predecessors = True))

#bellman_ford() Method:
import numpy as np
from scipy.sparse.csgraph import bellman_ford
from scipy.sparse import csr_matrix
Atif = np.array([[0, 1, 2], [1, 0, 0], [2, 0, 0]])

Atifne = csr_matrix(Atif)
print( bellman_ford (Atifne, return_predecessors = True))
