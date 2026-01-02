import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types
from config import SYSTEM_PROMPT
from functions.call_function import available_functions


def main():
    # load api_key
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Failed to load api key.")

    # parse and collect user messages
    parser = argparse.ArgumentParser(description="Gemini")
    parser.add_argument(
        "user_prompt",
        type=str,
        help="Prompt to give",
    )
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    # get a response
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions], system_instruction=SYSTEM_PROMPT
        ),
    )

    # display some information

    if response.usage_metadata is None:
        raise RuntimeError("Failed api request")

    # --verbose flag present
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(
            f"Prompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}"
        )
    if response.function_calls is not None:
        for function_call in response.function_calls:
            print(f"Calling function: {function_call.name}({function_call.args})")
    print(f"Response:\n{response.text}")


if __name__ == "__main__":
    main()
