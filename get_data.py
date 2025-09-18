 
# author_email: shyam10kwd@gmail.com
# author: Shyam Sundar
# author_github: iashyam

import requests
import json
import pandas as pd

base_url = "https://api.themoviedb.org/3"
image_url = "https://image.tmdb.org/t/p/w500"


def get_director_and_lead_actor(movie_id: id):
    """
    Function to get director and lead actor by movie ID.
    """
    url = f"{base_url}/movie/{movie_id}/credits?language=en-US"

    headers = {
        "accept": "application/json",
        "Authorization": "Bearer eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiI0NDY4YWEyYjUzNGQxY2YzMWNmZDMyYWVlOTFlOTY4NCIsIm5iZiI6MTc1Mzc5MzUxNS42MjMwMDAxLCJzdWIiOiI2ODg4YzNlYjM4NTVhNzAxNjQyNDc4ZjgiLCJzY29wZXMiOlsiYXBpX3JlYWQiXSwidmVyc2lvbiI6MX0.cDagE4zN9wGUb4df5Ow1Uejms1OETHSYlBDOXKZtUMc"
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        data = response.json()
        director = next((crew['name'] for crew in data['crew'] if crew['job'] == 'Director'), None)
        lead_actor = next((cast['name'] for cast in data['cast'] if cast['order'] == 0), None)
        return director, lead_actor
    else:
        print(f"Error: {response.status_code}")
        return None, None

def get_info_by_id(movie_id: id):
    """
    Function to get information by ID.
    """
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?language=en-US"

    headers = {
        "accept": "application/json",
        "Authorization": "Bearer eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiI0NDY4YWEyYjUzNGQxY2YzMWNmZDMyYWVlOTFlOTY4NCIsIm5iZiI6MTc1Mzc5MzUxNS42MjMwMDAxLCJzdWIiOiI2ODg4YzNlYjM4NTVhNzAxNjQyNDc4ZjgiLCJzY29wZXMiOlsiYXBpX3JlYWQiXSwidmVyc2lvbiI6MX0.cDagE4zN9wGUb4df5Ow1Uejms1OETHSYlBDOXKZtUMc"
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:

        # we only want the following things from the movies
        # title, poster_path, list of generes, language, description, director, lead actor 
        response_data = response.json()

        title = response_data.get("title")
        poster_path = response_data.get("poster_path")
        genres = [genre['name'] for genre in response_data.get("genres", [])]
        language = response_data.get("original_language")
        description = response_data.get("overview")

        # Get director and lead actor
        director, lead_actor = get_director_and_lead_actor(movie_id)

        final_data = {
            "title": title,
            "poster_path":  image_url + poster_path,
            "genres": genres,
            "language": language,
            "description": description,
            "director": director,
            "lead_actor": lead_actor
        }

        
        return final_data
    
    else:
        print(f"Error: {response.status_code}")
        return None
    


def get_excel_data(movie_list: list):
    """
    Function to get data from an Excel file.
    """

    list_of_movies = []
    for movie in movie_list:
        id = movie 
        movie_info = get_info_by_id(id)
        if movie_info:
            list_of_movies.append(movie_info)
    
    df = pd.DataFrame(list_of_movies)
    df.to_excel("movies.xlsx", index=False)


    

if __name__ == "__main__":
    movie_id_list = [278, 238, 240, 424, 389, 129, 155, 19404, 497, 496243]
    get_excel_data(movie_id_list)
    print("Data has been written to movies.xlsx")
    
    