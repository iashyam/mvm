import requests
from get_data import get_excel_data


def get_top_rated_movie_ids(api_key, n=10):
    base_url = "https://api.themoviedb.org/3/movie/top_rated"
    movie_ids = []
    page = 1

    while len(movie_ids) < n:
        response = requests.get(base_url, params={
            'api_key': api_key,
            'language': 'en-US',
            'page': page
        })

        if response.status_code != 200:
            raise Exception(f"API Error: {response.status_code} - {response.text}")

        data = response.json()
        results = data.get('results', [])

        for movie in results:
            if len(movie_ids) < n:
                movie_ids.append(movie['id'])
            else:
                break

        if data['total_pages'] == page:
            break  # No more pages

        page += 1

    return movie_ids

# Example usage:
if __name__ == "__main__":
    TMDB_API_KEY = "4468aa2b534d1cf31cfd32aee91e9684"  # Replace this with your actual API key
    n = 500  # Number of top movies to fetch
    try:
        top_movie_ids = get_top_rated_movie_ids(TMDB_API_KEY, n)
        print(f"Top {n} highest rated movie IDs:")
        print(top_movie_ids)
        print("printing to excel")
        get_excel_data(top_movie_ids)
        print("Data has been written to movies.xlsx")
    except Exception as e:
        print("Error:", e)
