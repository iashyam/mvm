import time
import requests
import os

debug = os.getenv("DEBUG", "False").lower() in ("true", "1", "t")

def two_digit(string: str):
    """
    Function to ensure a string is two digits, adding a beading zero if necessary.
    """
    try:
        int(string)  # Check if the string can be converted to an integer
    except ValueError:
        return string.zfill(2)
    string = str(int(string)-1)  # Convert to integer to remove leading zeros
    return string.zfill(2) 

def get_movies_list():
    """
    Function to get a list of movies.
    """

    current_year = time.strftime("%Y")
    current_month = time.strftime("%m")

    donwload_url = f"http://files.tmdb.org/p/exports/movie_ids_{two_digit(current_month)}_15_{current_year}.json.gz"

    #download the file
    response = requests.get(donwload_url)
    if debug: print(f"seding requests")
    if response.status_code == 200:
        movie_list = response.json()
        print(f"Downloaded {len(movie_list)} movies from TMDB.")
        #return movie_list
    else:
        print(f"Error: {response.status_code}")
        return None
    
# def get_movies_list():
#     """
#     Function to get a list of movies.
#     This is a placeholder function and should be implemented as needed.
#     """
#     # Placeholder for movie list retrieval logic
#     return []
#     movies = get_movies_list()
#     if movies:
#         print(f"Retrieved {len(movies)} movies.")
#     else:
#         print("Failed to retrieve movie list.")



if __name__ == "__main__":

    get_movies_list()