from api.jikan import search_anime
from utils.display import display_anime_details, display_search_results

def print_header():
    print("\n")
    print("╔══════════════════════════════════════════╗")
    print("║        🎌 Anime Search App               ║")
    print("║      Powered by Jikan & MyAnimeList      ║")
    print("╚══════════════════════════════════════════╝")
    

def get_user_choice(results):
    while True:
        try:
            choice = int(input("\nEnter number for details (0 to search again): "))
            if choice == 0:
                return None
            if 1 <= choice <= len(results):
                return results[choice - 1]
            else:
                print(f"Please enter a number between 1 and {len(results)}")
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    print_header()

    while True:
        query = input("\n🔍 Search Anime (or 'exit' to quit): ").strip()

        if query.lower() == "exit":
            print("\n👋 Goodbye!")
            break

        if not query:
            print("Please enter a search term.")
            continue

        print(f"\nSearching for '{query}'...")
        results = search_anime(query)

        if not results:
            print(f"No results found for '{query}'. Try again.")
            continue

        display_search_results(results)

        selected = get_user_choice(results)

        if selected is None:
            continue

        display_anime_details(selected)


if __name__ == "__main__":
    main()