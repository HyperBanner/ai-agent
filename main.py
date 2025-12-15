import os
import argparse
from dotenv import load_dotenv
from google import genai


def main():
    # load api_key
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Failed to load api key.")

    # parse user prompt
    parser = argparse.ArgumentParser(description="Gemini")
    parser.add_argument(
        "user_prompt",
        type=str,
        help="The prompt the user gave as an argument in the CLI",
    )
    args = parser.parse_args()

    # get a response
    client = genai.Client(api_key=api_key)
    contents = args.user_prompt
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=contents,
    )

    # display information
    if response.usage_metadata is None:
        raise RuntimeError("Failed api request")
    print(f"User prompt: {contents}")
    print(
        f"Prompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}"
    )
    print(f"Response:\n{response.text}")


if __name__ == "__main__":
    main()
