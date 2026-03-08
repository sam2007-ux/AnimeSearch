from api.jikan import search_anime

if __name__ == '__main__':
    choice = input("Search Anime: ")
    results = search_anime(choice)
    
    if not results:
        print("No results found.")
    else:
        print(f"\n--- Results for '{choice}' ---")
        for anime in results:
            title = anime.get('title', 'Unknown')
            score = anime.get('score', 'N/A')
            episodes = anime.get('episodes', '?')
            status = anime.get('status', 'Unknown')
            
            print(f"⭐ {score:} | {title} ({episodes} eps) - [{status}]")
