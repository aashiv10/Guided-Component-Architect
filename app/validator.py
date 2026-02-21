import re
from typing import List, Tuple
from .utils import load_design_system


HEX_RE = re.compile(r"#(?:[0-9a-fA-F]{3}){1,2}\b")
RGB_HSL_RE = re.compile(r"\b(?:rgb|rgba|hsl|hsla)\s*\(", re.IGNORECASE)


def _balanced_pairs_ok(s: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in ")]}":
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
    return len(stack) == 0


def _balanced_backticks_ok(s: str) -> bool:
    # Basic: even count of ` (not perfect, but solid for our use)
    return s.count("`") % 2 == 0


def _must_contain(pattern: str, code: str, msg: str, errs: List[str]) -> None:
    if not re.search(pattern, code, flags=re.MULTILINE | re.DOTALL):
        errs.append(msg)


def validate(code: str) -> Tuple[bool, List[str]]:
    """
    Returns: (ok, errors)
    Strict validation:
      - Angular structure checks
      - Bracket/backtick sanity
      - Design token enforcement (no unauthorized colors)
      - :host CSS vars recommended/required
    """
    errs: List[str] = []

    if not code or not code.strip():
        return False, ["Empty output"]

    # --------- 1) Structural sanity checks ----------
    if not _balanced_pairs_ok(code):
        errs.append("Syntax check failed: unbalanced brackets/braces/parentheses.")

    if not _balanced_backticks_ok(code):
        errs.append("Syntax check failed: unbalanced backticks in template/styles.")

    # Must have Angular standalone component shape
    _must_contain(r"@Component\s*\(", code, "Missing @Component decorator.", errs)
    _must_contain(r"\bstandalone\s*:\s*true\b", code, "Missing 'standalone: true'.", errs)
    _must_contain(r"\btemplate\s*:\s*`", code, "Missing template backtick string (template: `...`).", errs)
    _must_contain(r"\bstyles\s*:\s*\[\s*`", code, "Missing styles backtick string (styles: [`...`]).", errs)
    _must_contain(r"export\s+class\s+\w+", code, "Missing exported component class.", errs)

    # --------- 2) Load design tokens ----------
    tokens = load_design_system()

    # Adjust these paths if your design_system.json differs
    colors = tokens.get("colors", {})
    radius = tokens.get("borderRadius", {})
    font = tokens.get("font", {})

    primary = colors.get("primary")
    surface = colors.get("surface")
    text = colors.get("text")

    radius_md = radius.get("md") or radius.get("medium")  # fallback
    font_family = font.get("family")

    if not primary or not surface or not text:
        errs.append("Design system missing required colors: colors.primary/surface/text.")
    if not radius_md:
        errs.append("Design system missing required radius: borderRadius.md.")
    if not font_family:
        errs.append("Design system missing required font: font.family.")

    # If token file is incomplete, stop deeper checks
    if errs:
        return False, errs

    allowed_hex = {primary.lower(), surface.lower(), text.lower()}

    # --------- 3) Enforce: No forbidden colors ----------
    found_hex = {m.group(0).lower() for m in HEX_RE.finditer(code)}
    forbidden_hex = sorted(list(found_hex - allowed_hex))
    if forbidden_hex:
        errs.append(
            "Found forbidden hex color(s) not in design tokens: "
            + ", ".join(forbidden_hex)
        )

    # Optional: disallow rgb()/hsl()
    if RGB_HSL_RE.search(code):
        errs.append("Found rgb()/hsl() color usage. Use token colors only.")

    # --------- 4) Enforce: token values must appear ----------
    # Ensure each required token value is actually used somewhere in code
    for name, val in [
        ("colors.primary", primary),
        ("colors.surface", surface),
        ("colors.text", text),
        ("borderRadius.md", radius_md),
        ("font.family", font_family),
    ]:
        if val not in code:
            errs.append(f"Token value not found in output: {name}='{val}'")

    # --------- 5) Enforce: :host CSS vars block ----------
    # Recommended: the component defines CSS vars under :host
    host_block = re.search(r":host\s*\{.*?\}", code, flags=re.DOTALL)
    if not host_block:
        errs.append("Missing ':host { ... }' styles block with design tokens.")
    else:
        hb = host_block.group(0)
        # Require key vars
        required_vars = [
            ("--color-primary", primary),
            ("--color-surface", surface),
            ("--color-text", text),
        ]
        for var_name, var_val in required_vars:
            if var_name not in hb:
                errs.append(f"Missing CSS variable in :host: {var_name}")
            if var_val not in hb:
                errs.append(f"CSS variable {var_name} does not use token value '{var_val}'")

        if radius_md not in hb:
            errs.append(f":host block does not include radius token value '{radius_md}'")
        if font_family not in hb:
            errs.append(f":host block does not include font token value '{font_family}'")

    ok = len(errs) == 0
    return ok, errs