import sys


def main():
    """Main function to process and analyze player scores."""
    print("=== Player Score Analytics ===")

    try:
        num_players = len(sys.argv) - 1

        if num_players > 0:
            scores = [int(x) for x in sys.argv[1:]]
            print(f"Scores processed: {scores}")

            # Calculate statistics
            high_score = max(scores)
            low_score = min(scores)
            total_score = sum(scores)
            average_score = total_score / num_players
            score_range = high_score - low_score

            # Display results
            print(
                f"Total players: {num_players}\n"
                f"Total score: {total_score}\n"
                f"Average score: {average_score:.2f}\n"
                f"High score: {high_score}\n"
                f"Low score: {low_score}\n"
                f"Score range: {score_range}"
            )
        else:
            print("No scores provided. Usage: python3 ft_score_analytics.py "
                  "<score1> <score2> ...")

    except ValueError:
        print("ERROR! Only numeric values are allowed!")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
