import argparse
import json
import string
from nltk.stem import PorterStemmer


STEMMER = PorterStemmer()

with open("data/stopwords.txt", "r") as f:
    STOPWORDS = set(f.read().splitlines())

def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using BM25")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    match args.command:
        case "search":
            print(f"Searching for: {args.query}")

            # Load the dataset
            with open("data/movies.json", "r") as f:
                data = json.load(f)
                movie_list = data["movies"]


            # Perform the search

            query_tokens = preprocess_text(args.query)
            results = [movie for movie in movie_list if any(token in " ".join(preprocess_text(movie["title"])) for token in query_tokens)]

            # Print the results
            for index, movie in enumerate(results[:5]):
                print(f"{index + 1}. {movie['title']}")
            
        case _:
            parser.print_help()

def preprocess_text(text:str) -> list[str]:

    #Lowercase Handling
    text = text.lower()

    #Remove Punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))

    #Tokenization
    tokens = text.split()

    #Remove Stopwords
    tokens = [token for token in tokens if token not in STOPWORDS]

    #Stemming
    tokens = [STEMMER.stem(token) for token in tokens]


    return tokens


if __name__ == "__main__":
    main()