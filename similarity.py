import numpy as np

def cosine_similarity(vector_1, vector_2):
    v1= np.array(vector_1)
    v2 = np.array(vector_2)
    return np.dot(v1,v2)/(
        np.linalg.norm(v1)*
        np.linalg.norm(v2)
    )