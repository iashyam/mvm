import numpy as np
import pandas as pd

MATCHING_THRESHOLD = 0.6

movies = pd.read_excel('movies.xlsx')

number_of_movies = 1000 # len(movies)

def create_matrix(user_dict: dict) -> np.array:
    number_of_users = len(user_dict)
    matrix = np.zeros(shape=(number_of_users, number_of_movies))
    for index, user in enumerate(user_dict.keys()):
        for movie in user_dict[user]:
            matrix[index][movie] = 1
        
        #mnormalisation 
        matrix[index] /= np.sqrt(sum(matrix[index]))

    return matrix 

def similarity_score(matrix: np.array) -> float:
    return np.dot(matrix , matrix.T)

def get_matches(user_dict: dict):
    matrix = create_matrix(user_dict)
    sm = similarity_score(matrix)
    indices = np.argwhere((sm>MATCHING_THRESHOLD) & (sm<0.99)) #0.99 is to prevent matching with itself.
    values = sm[(sm>MATCHING_THRESHOLD) & (sm<0.99)]

    return indices, values

if __name__=="__main__":


    import random 
    Nu = 100 #number of users
    Nm = 1000 #number of movies

    # curate data:
    user_dict = {}
    for _ in range(Nu):
        u = str(random.randint(0, 50))
        if not u in user_dict.keys():
            liked_movies_number = random.randint(50,899)
            user_dict[u] = list(np.random.randint(0, 999, size=(liked_movies_number))) 

    indices, values = get_matches(user_dict)
    print(indices)
    print(values)

    '''
    for idx, val in zip(indices, values):
        print(idx, val)
    '''
