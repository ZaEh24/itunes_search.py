import requests
search_term = input("Please enter a search term: ")
url = "https://itunes.apple.com/search"
parameters = {
    "term": search_term,
    "entity": "album"
}
response = requests.get(url, params=parameters)
data = response.json()
print(f"The search returned {data['resultCount']} results")
for album in data["results"]:
    artist = album.get("artistName")
    album_name = album.get("collectionName")
    tracks = album.get("trackCount")
    print(f"Artist: {artist} - Album: {album_name} - Track Count: {tracks}")
