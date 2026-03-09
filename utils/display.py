def display_search_results(results):
    print("\n===== Search Results =====\n")
    for i, anime in enumerate(results, start=1):
        title = anime.get("title", "Unknown Title")
        score = anime.get("score", "N/A")
        episodes = anime.get("episodes", "N/A")
        print(f"{i}. {title} | ⭐ {score} | 📺 {episodes} eps")


def display_anime_details(anime):
    title = anime.get("title", "Unknown")
    score = anime.get("score", "N/A")
    episodes = anime.get("episodes", "N/A")
    status = anime.get("status", "N/A")
    synopsis = anime.get("synopsis", "No synopsis available.")

    genres = [g["name"] for g in anime.get("genres", [])]
    genre_str = ", ".join(genres) if genres else "N/A"

    print(
        f"\n"
        f"╔══════════════════════════════════════╗\n"
        f"║           🎌 Anime Details           ║\n"
        f"╠══════════════════════════════════════╣\n"
        f"║ Title    : {title}\n"
        f"║ Score    : ⭐ {score}\n"
        f"║ Episodes : {episodes}\n"
        f"║ Status   : {status}\n"
        f"║ Genres   : {genre_str}\n"
        f"╠══════════════════════════════════════╣\n"
        f"║ Synopsis :\n"
        f"║ {synopsis}\n"
        f"╚══════════════════════════════════════╝\n"
    )