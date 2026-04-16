from textwrap import dedent
import os

try:
    from openai import OpenAI
except ImportError:
    OpenAI = None


def local_fallback_response(intent, student_input):
    question = student_input.lower()

    if intent == "concept_explanation":
        if "variable" in question:
            return dedent(
                """
                Explanation:
                A variable in Python is a name that stores a value so you can use it later in your program.

                Example:
                x = 5
                print(x)

                Here, `x` is the variable and `5` is the value stored in it.
                """
            ).strip()

        if "function" in question:
            return dedent(
                """
                Explanation:
                A function is a reusable block of code that performs a specific task.

                Example:
                def greet():
                    print("Hello")

                greet()
                """
            ).strip()

        if "loop" in question:
            return dedent(
                """
                Explanation:
                A loop repeats code multiple times.

                Example:
                for i in range(3):
                    print(i)
                """
            ).strip()

        return dedent(
            f"""
            Explanation:
            It sounds like you want to understand a Python concept.

            Your question:
            "{student_input}"
            """
        ).strip()

    if intent == "debugging_help":
        if "loop" in question:
            return dedent(
                """
                Debugging help:
                If a loop never stops, the condition may stay true forever.

                Example:
                x = 0
                while x < 5:
                    print(x)

                This never ends because `x` never changes.
                """
            ).strip()

        return dedent(
            f"""
            Debugging help:
            Check the error message, line number, indentation, variable names, and punctuation.

            Your question:
            "{student_input}"
            """
        ).strip()

    if intent == "hint_request":
        return dedent(
            f"""
            Hint:
            Break the problem into smaller steps.

            Your request:
            "{student_input}"
            """
        ).strip()

    if intent == "answer_check":
        return dedent(
            f"""
            Answer check:
            Test your code with a very small example and compare the result to what you expect.

            Your request:
            "{student_input}"
            """
        ).strip()

    if intent == "practice_request":
        return dedent(
            """
            Practice problem:
            Write a Python function called `is_even(n)` that returns `True` if a number is even and `False` otherwise.
            """
        ).strip()

    return "I could not determine the tutoring intent clearly."


def build_prompt(intent, student_input):
    return dedent(
        f"""
        You are an intelligent tutor for introductory Python.

        The student's intent has already been classified as: {intent}

        Rules:
        - Be beginner-friendly.
        - Be accurate and concise.
        - If the intent is hint_request, give only a hint and do not fully solve it.
        - If the intent is debugging_help, explain likely causes and suggest how to fix them.
        - If the intent is answer_check, evaluate the student's answer gently and explain why.
        - If the intent is practice_request, create one short beginner practice problem.
        - Use simple examples when helpful.
        - Do not assume advanced Python knowledge.

        Student input:
        {student_input}
        """
    ).strip()


def generate_response(intent, student_input):
    api_key_present = bool(os.environ.get("OPENAI_API_KEY"))

    if OpenAI is None or not api_key_present:
        return local_fallback_response(intent, student_input)

    try:
        client = OpenAI()
        response = client.responses.create(
            model="gpt-5.4",
            input=build_prompt(intent, student_input),
        )
        text = getattr(response, "output_text", "").strip()
        if text:
            return text
        return local_fallback_response(intent, student_input)
    except Exception as exc:
        return (
            f"{local_fallback_response(intent, student_input)}\n\n"
            f"[LLM fallback used because API call failed: {exc}]"
        )