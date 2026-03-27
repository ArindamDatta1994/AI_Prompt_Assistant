import argparse
import json
from assistant import generate_summary_and_actions
from utils import read_file

def main():
    parser = argparse.ArgumentParser(
        description="Prompt-First Assistant (CLI)"
    )

    parser.add_argument(
        "--file",
        type=str,
        help="Path to input text file"
    )

    parser.add_argument(
        "--text",
        type=str,
        help="Direct input text"
    )

    parser.add_argument(
        "--output",
        type=str,
        default="output.json",
        help="Output JSON file"
    )

    args = parser.parse_args()

    if args.file:
        text = read_file(args.file)
    elif args.text:
        text = args.text
    else:
        print("❌ Provide --file or --text")
        return

    result = generate_summary_and_actions(text)

    # Print result
    print("\n--- Result ---")
    print(json.dumps(result, indent=2))

    # Save to file
    with open(args.output, "w") as f:
        json.dump(result, f, indent=2)

    print(f"\n✅ Saved to {args.output}")


if __name__ == "__main__":
    main()