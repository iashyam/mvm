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

def similarity_score(matrix_boys: np.array, matrix_girls: np.array) -> np.array:
    return np.dot(matrix_boys , matrix_girls.T)

def get_matches(user_dict_boys: dict, user_dict_girls: dict):
    matrix_boys = create_matrix(user_dict_boys)
    matrix_girls = create_matrix(user_dict_girls)
    sm = similarity_score(matrix_boys, matrix_girls)
    indices = np.argwhere((sm>MATCHING_THRESHOLD) & (sm<0.99)) #0.99 is to prevent matching with itself.
    values = sm[(sm>MATCHING_THRESHOLD) & (sm<0.99)]

    couples = []
    for boy, girl in indices:
        couples.append([list(user_dict_boys.keys())[boy], list(user_dict_girls.keys())[girl]])

    return couples, values

if __name__=="__main__":


    import random 
    Nu = 100 #number of users
    Nm = 1000 #number of movies

    # curate data:
    user_dict_boys = {}
    for _ in range(Nu):
        u = str(random.randint(0, 70))
        if not u in user_dict_boys.keys():
            liked_movies_number = random.randint(50,899)
            user_dict_boys[u] = list(np.random.randint(0, 999, size=(liked_movies_number))) 

    user_dict_girls = {}
    for _ in range(Nu):
        u = str(random.randint(71, 100))
        if not u in user_dict_girls.keys():
            liked_movies_number = random.randint(50,899)
            user_dict_girls[u] = list(np.random.randint(0, 999, size=(liked_movies_number))) 


    indices, values = get_matches(user_dict_boys, user_dict_girls)
    print(indices)
    print(values)

    '''
    for idx, val in zip(indices, values):
        print(idx, val)
    '''
