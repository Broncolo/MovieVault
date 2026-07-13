from api import fetch_movie_data, movie_from_api_data
from report import format_movie_report, display_menu, view_history
from storage import load_history, save_to_history


def search_movie() -> None:
    title = input("Enter movie title: ").strip()
    data = fetch_movie_data(title)
    movie = movie_from_api_data(data)
    save_to_history(movie)
    print(format_movie_report(movie))


def main() -> None:
    
    while True:
        print(display_menu())
        choice = input("Choose an option: ").strip()
        match choice:
            case "1":
                search_movie()
            case "2":
                print(view_history(load_history()))
            case "3":
                print("Program has been exited.")
                break
            case _:
                print("Invalid option.")



if __name__ == "__main__":
    main()