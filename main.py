import json

from parser.pgn_parser import parse_game
from analysis.stockfish import create_engine, analyze_game, format_evaluation

USERNAME = "phillipphan11"


# Loads raw games.
def load_games(username: str) -> list:
    with open(f"data/raw/{username}.json", "r", encoding="utf-8") as file:
        games = json.load(file)

    return games


# Parses raw games.
def parse_games(games: list) -> list:
    parsed_games = []

    for game_data in games:
        game = parse_game(game_data["pgn"])
        parsed_games.append(game)

    return parsed_games


def main():
    print("Starting ChessDNA...")

    # Load raw games.
    games = load_games(USERNAME)
    print(f"Successfully loaded {len(games)} games.")

    # Parse games.
    parsed_games = parse_games(games)
    print(f"Successfully parsed {len(parsed_games)} games.")

    if not parsed_games:
        print("No games available to analyze.")
        return

    # Select only the first game.
    test_game = parsed_games[0]

    print("\nStarting Stockfish analysis...")

    engine = create_engine()

    try:
        analysis = analyze_game(engine, test_game)

        print("\nStockfish analysis complete!")
        print(f"Moves analyzed: {len(analysis)}")

        for move in analysis:
            print(
                f"Move {move['move_number']}: "
                f"{move['move']} | "
                f"Classification: {move['move_classification']} | "
                f"Best evaluation: {format_evaluation(move['best_evaluation'])} | "
                f"Your evaluation: {format_evaluation(move['your_evaluation'])} | "
                f"Evaluation loss: {move['evaluation_loss']:.2f}"
            )

    finally:
        engine.quit()


if __name__ == "__main__":
    main()
