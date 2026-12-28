import requests

query = input("Search for a book title: ")
url = f"https://openlibrary.org/search.json?q={query}"
headers = {
        "Pythoning: python-learning"
        "https://jsonplaceholder.typicode.com"
        }

try:
    response = requests.get(url, headers=headers, timeout=8)
    if response.status_code == 200:

        data = response.json()
        
        # Grab the first 3 results
        print(f"\nFound {data['numFound']} books total. Here are the top ones:\n")
        
        for i, book in enumerate(data['docs'][:10], 1):
            title = book.get('title')
            author = book.get('author_name', ['Unknown Author'])[0]
            print(f"{i}. {title} by {author}")
    elif response.status_code == 400:
        print("Error 400: You sent a bad request. Check your spelling.")
    elif response.status_code == 404:
        print("Error 404: That book/search doesn't exist.")
    elif response.status_code == 500:
        print("Error 500: The Open Library server is having a bad day. Try later.")

except requests.exceptions.Timeout:
    print("Server is too slow!")
except requests.exceptions.ConnectionError:
    print("Please chech you internet connection!")
except Exception as other_err: print(f"EROR: {other_err}")