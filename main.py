from config import SYSTEM_PROMPT, MODEL_NAME, TEMP
from call_functions import available_functions, call_function
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types, errors
import argparse


def _gen_agent():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        print("GEMINI_API_KEY not found in environment variables.")
        return None

    client = genai.Client(api_key=api_key)
    return client


def _parse_args():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    return args


def verbose_reponse(args, response):
    r = response
    if args.verbose:
        prompt_tokens = r.usage_metadata.prompt_token_count
        response_tokens = r.usage_metadata.candidates_token_count
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {prompt_tokens}")
        print(f"Response tokens: {response_tokens}")


def model_response(client, messages):
    try:
        r = client.models.generate_content(
            model=MODEL_NAME,
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=SYSTEM_PROMPT,
            ),
        )
        if r.usage_metadata is None:
            raise RuntimeError("API request failed...")
        else:
            return r

    except errors.ServerError as e:
        print(f"Temporary server error: {e}")


def model_func_calls(response, args):
    r = response
    function_results = []
    if r.function_calls:
        for func in r.function_calls:
            function_call_result = call_function(func)
            if not function_call_result.parts:
                raise Exception("Empty parts returned")
            elif not function_call_result.parts[0].function_response:
                raise Exception("Empty response object returned")
            elif not function_call_result.parts[0].function_response.response:
                raise Exception("Empty response returned")
            else:
                function_results.append(function_call_result.parts[0])
                if args.verbose:
                    print(
                        f"-> {function_call_result.parts[0].function_response.response}"
                    )
                return function_results


def main():
    args = _parse_args()
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    client = _gen_agent()

    for i in range(20):
        response = model_response(client, messages)
        if response.candidates:
            for c in response.candidates:
                messages.append(c.content)
        if response.function_calls:
            func_calls = model_func_calls(response, args)
            if func_calls:
                messages.append(types.Content(role="user", parts=func_calls))
        else:
            print(response.text or "No text response from model.")
            break
    return


if __name__ == "__main__":
    main()
