import argparse
import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types
from config import SYSTEM_PROMPT
from call_function import available_functions, call_function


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

    # response feedback loop
    client = genai.Client(api_key=api_key)
    response = None
    for _ in range(20):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions], system_instruction=SYSTEM_PROMPT
            ),
        )

        # check response history
        if response.candidates:
            for candidate in response.candidates:
                if candidate.content is not None:
                    messages.append(candidate.content)

        # display some information
        if response.usage_metadata is None:
            raise RuntimeError("Failed api request")

        if args.verbose:  # --verbose flag present
            print(f"User prompt: {args.user_prompt}")
            print(
                f"Prompt tokens: {response.usage_metadata.prompt_token_count}\nResponse tokens: {response.usage_metadata.candidates_token_count}"
            )

        # call functions
        function_results = []
        if response.function_calls is not None:
            for function_call in response.function_calls:
                function_call_result = call_function(function_call)
                if not function_call_result.parts:
                    raise Exception("Empty function_call_result parts list")
                if function_call_result.parts[0].function_response is None:
                    raise Exception("Function response object not found")
                if function_call_result.parts[0].function_response.response is None:
                    raise Exception("Function response not found")
                function_results.append(function_call_result.parts[0])
                if args.verbose:  # --verbose flag present
                    print(
                        f"-> {function_call_result.parts[0].function_response.response}"
                    )
            messages.append(types.Content(role="user", parts=function_results))
        else:
            print(f"Response:\n{response.text}")
            break
    else:
        print("Something went wrong. Iteration limit reached without a final response.")
        sys.exit(1)


if __name__ == "__main__":
    main()
