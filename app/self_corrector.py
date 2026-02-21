from typing import List, Tuple
import re
from .generator import generate_component
from .validator import validate

def apply_edit_instruction(existing_code: str, instruction: str) -> str:
    """
    Lightweight deterministic editor (works without OpenAI).
    Supports common follow-ups like: rounded button, change text, etc.
    """
    code = existing_code

    ins = instruction.lower()

    # 1) Make button fully rounded
    if "round" in ins and "button" in ins:
        # replace any border-radius style on button to 9999px or var
        code = re.sub(
            r'(button[^>]*style="[^"]*border-radius:)[^;"]+',
            r'\g<1> 9999px',
            code,
            flags=re.IGNORECASE
        )

    # 2) Make card more blur / glassy
    if "more glass" in ins or "more blur" in ins:
        code = code.replace("backdrop-blur-md", "backdrop-blur-xl")

    # 3) Add Remember me checkbox (simple add before button)
    if "remember" in ins and "checkbox" in ins:
        if "Remember me" not in code:
            code = code.replace(
                "</input>\n        <button",
                "</input>\n        <label class=\"flex items-center gap-2 mb-4 text-sm\"><input type=\"checkbox\" /> Remember me</label>\n        <button"
            )

    return code

def agentic_loop_create(user_prompt: str, max_attempts: int = 2) -> Tuple[str, bool, int, List[List[str]]]:
    errors_by_attempt: List[List[str]] = []

    code = generate_component(user_prompt)
    ok, errs = validate(code)
    errors_by_attempt.append(errs)
    attempts = 1

    while (not ok) and attempts < max_attempts:
        code = generate_component(user_prompt)
        ok, errs = validate(code)
        errors_by_attempt.append(errs)
        attempts += 1

    return code, ok, attempts, errors_by_attempt

def agentic_loop_edit(existing_code: str, instruction: str, max_attempts: int = 2) -> Tuple[str, bool, int, List[List[str]]]:
    errors_by_attempt: List[List[str]] = []

    code = apply_edit_instruction(existing_code, instruction)
    ok, errs = validate(code)
    errors_by_attempt.append(errs)
    attempts = 1

    while (not ok) and attempts < max_attempts:
        code = apply_edit_instruction(code, instruction)
        ok, errs = validate(code)
        errors_by_attempt.append(errs)
        attempts += 1

    return code, ok, attempts, errors_by_attempt