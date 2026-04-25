#Sparse data is the data that has mostly unused elemnts. like the elements that dont carry any info

import numpy as np
from scipy.sparse import csr_matrix
Atif = np.array([0, 0, 0, 0, 0, 1, 1, 0, 2])
print(csr_matrix(Atif))

import numpy as np
from scipy.sparse import csr_matrix
Atif = np.array([[0, 0 ,0], [0, 0, 1], [1, 0, 2]])
print(csr_matrix(Atif).data)

import numpy as np
from scipy.sparse import csr_matrix
Atif = np.array([[0, 0 ,0], [0, 0, 1], [1, 0, 2]])
print(csr_matrix(Atif).count_nonzero())

import numpy as np
from scipy.sparse import csr_matrix
Atif = np.array([[0, 0 ,0], [0, 0, 1], [1, 0, 2]])
Atifnew = csr_matrix(Atif)
Atifnew.eliminate_zeros()
print(Atifnew)


import numpy as np
from scipy.sparse import csr_matrix
Atif = np.array([[0, 0 ,0], [0, 0, 1], [1, 0, 2]])
Atifnew = csr_matrix(Atif)
Atifnew.sum_duplicates()
print(Atifnew)


import numpy as np
from scipy.sparse import csr_matrix
Atif = np.array([[0, 0 ,0], [0, 0, 1], [1, 0, 2]])
Atifnew = csr_matrix(Atif).tocsc()
print(Atifnew)