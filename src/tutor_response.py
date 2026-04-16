from textwrap import dedent


def generate_response(intent, student_input):
    if intent == "concept_explanation":
        return dedent(
            f"""
            Explanation:
            It sounds like you want to understand a Python concept. Start by identifying the key term in your question
            and thinking about what job it performs in a program.

            Beginner-friendly guidance:
            - Focus on what the concept does
            - Think about a tiny example
            - Ask what input goes in and what output comes out

            Based on your question:
            "{student_input}"

            Simple example:
            A `for` loop repeats a block of code for each item in a sequence.
            """
        ).strip()

    if intent == "debugging_help":
        return dedent(
            f"""
            Debugging help:
            Read the error message carefully and check the exact line where the problem starts.

            Good debugging steps:
            - Check spelling of variable names
            - Check indentation
            - Check punctuation like colons, commas, and parentheses
            - Print intermediate values to see what is happening

            Your question:
            "{student_input}"

            Hint:
            Try reducing the program to the smallest example that still shows the bug.
            """
        ).strip()

    if intent == "hint_request":
        return dedent(
            f"""
            Hint only:
            Break the problem into smaller steps before writing the full code.

            Suggested strategy:
            1. Identify the inputs
            2. Decide what output you need
            3. Write one small part first
            4. Test after each change

            Your request:
            "{student_input}"
            """
        ).strip()

    if intent == "answer_check":
        return dedent(
            f"""
            Answer check:
            I can help you verify whether your approach looks correct.

            Things to check:
            - Does the code match the question requirements?
            - Are variable names consistent?
            - Does the function return the expected value?
            - Did you test at least one example case?

            Your request:
            "{student_input}"

            Next step:
            Compare your output with a simple test case you can compute by hand.
            """
        ).strip()

    if intent == "practice_request":
        return dedent(
            """
            Practice problem:
            Write a Python function called `count_even_numbers(nums)` that returns how many even numbers are in a list.

            Follow-up:
            - What input does the function take?
            - What should it return?
            - Which loop would you use?

            Optional self-check:
            What should the function return for `[1, 2, 3, 4, 6]`?
            """
        ).strip()

    return "I could not determine the tutoring intent clearly."