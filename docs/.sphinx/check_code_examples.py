"""Check JSON/YAML code fences in Markdown without treating excerpts as documents.

Run ``python docs/.sphinx/check_code_examples.py`` from the repository root. The
baseline records existing failures; every fence and embedded JSON body is
reported, including skips and known failures. New failures exit non-zero.
"""

import argparse
import json
import re
from pathlib import Path

import yaml
from markdown_it import MarkdownIt


DOCS = Path(__file__).resolve().parents[1]
BASELINE = Path(__file__).with_name("code-example-baseline.txt")
ELLIPSIS = re.compile(r"(?<![\w.])\.{3}(?![\w.])")
YAML_OMISSION = re.compile(r"(?m)^(?P<indent> *)\.\.\.\s*$")
YAML_LIST_OMISSION = re.compile(r"(?m)^(?P<indent> *)- \.\.\.\s*$")
LANGUAGES = {"json", "yaml", "yml"}


def replace_ellipses(text):
    """Substitute standalone JSON placeholders, preserving strings and newlines."""
    result = []
    containers = []
    quoted = False
    escaped = False
    index = 0
    while index < len(text):
        char = text[index]
        if quoted:
            result.append(char)
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                quoted = False
            index += 1
            continue
        if char == '"':
            quoted = True
        match = ELLIPSIS.match(text, index)
        if match:
            previous = next((c for c in reversed(result) if not c.isspace()), "")
            member = containers and containers[-1] == "{" and previous in "{,"
            result.append('"__omitted__": null' if member else "null")
            index = match.end()
            continue
        if char in "{[":
            containers.append(char)
        elif char in "}]" and containers:
            containers.pop()
        result.append(char)
        index += 1
    return "".join(result)


def validate_json(text):
    normalized = replace_ellipses(text)
    try:
        json.loads(normalized)
    except json.JSONDecodeError as error:
        return "FAIL", f"JSON: {error.msg}", error.lineno - 1
    detail = "valid JSON (ellipses substituted)" if normalized != text else "valid JSON"
    return "PASS", detail, 0


def is_json_excerpt(text):
    """Recognize comma-terminated objects and adjacent list entries.

    Parse the first object rather than using a regex on '}, {', which can also
    appear inside an otherwise valid document.
    """
    normalized = replace_ellipses(text).lstrip()
    try:
        _, end = json.JSONDecoder().raw_decode(normalized)
    except json.JSONDecodeError:
        return False
    rest = normalized[end:].strip()
    return rest == "," or bool(re.match(r"^,\s*[{[]", rest))


def check_json(text):
    stripped = text.strip()
    if not stripped:
        return [("SKIP", "empty block", 0)]
    if not stripped.startswith(("{", "[")):
        return [("SKIP", "JSON fragment (no enclosing object or array)", 0)]
    if is_json_excerpt(stripped):
        return [("SKIP", "JSON excerpt (list entries without enclosing array)", 0)]
    return [validate_json(text)]


def embedded_json(lines):
    """Return the JSON body of an assertion, if it starts on its own line."""
    start = next((i for i, line in enumerate(lines) if line == "{"), None)
    if start is None:
        return None
    end = next((i for i in range(start + 1, len(lines)) if lines[i] == "}"), None)
    # If the body is truncated, retain the text up to the signature for a
    # useful parse error rather than classifying it as a fragment.
    if end is None:
        end = next((i for i in range(start + 1, len(lines)) if not lines[i].strip()), len(lines)) - 1
    return start, "\n".join(lines[start : end + 1])


def check_yaml(text):
    lines = text.splitlines()
    if not text.strip():
        return [("SKIP", "empty block", 0)]
    body = embedded_json(lines) if "sign-key-sha3-384:" in text else None
    if body is not None:
        start, json_text = body
        return [("SKIP", "mixed-format assertion headers and signature", 0)] + [
            (status, "embedded " + detail, start + offset)
            for status, detail, offset in check_json(json_text)
        ]
    if "sign-key-sha3-384:" in text and "\n\n" in text:
        return [("SKIP", "assertion with signature (not a YAML document)", 0)]
    if not any(line.strip() and not line.lstrip().startswith("#") for line in lines):
        return [("SKIP", "comment-only YAML", 0)]
    if lines[0].lstrip() != lines[0]:
        return [("SKIP", "indented YAML excerpt", 0)]
    # A standalone ellipsis is shorthand for omitted mapping fields; a list
    # entry '- ...' stands for an omitted value. Do not rewrite quoted text.
    normalized = YAML_LIST_OMISSION.sub(r"\g<indent>- null", text)
    normalized = YAML_OMISSION.sub(r"\g<indent>__omitted__: null", normalized)
    if re.search(r"(?m)^\s*\.{2}\s*$", normalized):
        return [("SKIP", "YAML template with unsupported '..' placeholder", 0)]
    # A comparison table or command output can be labelled YAML but isn't a
    # YAML example. Its first row will not be a mapping or a sequence.
    first = next((line for line in normalized.splitlines() if line.strip() and not line.lstrip().startswith("#")), "")
    if first and not (first.lstrip().startswith(("-", "{", "[", "---")) or ":" in first):
        return [("SKIP", "non-YAML text in YAML fence", 0)]
    try:
        yaml.safe_load(normalized)
    except yaml.YAMLError as error:
        mark = getattr(error, "problem_mark", None)
        detail = getattr(error, "problem", str(error))
        return [("FAIL", f"YAML: {detail}", mark.line if mark else 0)]
    return [("PASS", "valid YAML (ellipses substituted)" if normalized != text else "valid YAML", 0)]


def inspect_fences(path, docs):
    source = path.read_text(encoding="utf-8")
    for token in MarkdownIt("commonmark").parse(source):
        if token.type != "fence":
            continue
        language = token.info.split(maxsplit=1)[0].lower() if token.info.strip() else ""
        if language not in LANGUAGES:
            continue
        first_line = token.map[0] + 2  # 1-based first line inside the fence
        results = check_json(token.content) if language == "json" else check_yaml(token.content)
        for status, detail, offset in results:
            # Use the fence line for stable baseline keys, and the precise
            # content line for diagnostics.
            key = f"{path.relative_to(docs)}:{token.map[0] + 1}"
            if detail.startswith("embedded "):
                key += ":embedded"
            yield key, first_line + offset, status, language, detail


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--docs", type=Path, default=DOCS, help="Markdown source directory")
    parser.add_argument("--baseline", type=Path, default=BASELINE, help="Known failures file")
    args = parser.parse_args()
    docs = args.docs.resolve()
    known = {
        key: detail for line in args.baseline.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
        for key, detail in [line.split(" | ", 1)]
    }
    counts = {"PASS": 0, "FAIL": 0, "KNOWN": 0, "SKIP": 0}
    observed = set()
    for path in sorted(docs.rglob("*.md")):
        if ".sphinx" in path.parts or "_build" in path.parts:
            continue
        for key, line, status, language, detail in inspect_fences(path, docs):
            if status == "FAIL" and known.get(key) == detail:
                status = "KNOWN"
                observed.add(key)
            counts[status] += 1
            print(f"{path}:{line}: {status} [{language}] {detail}")
    stale = known.keys() - observed
    for key in sorted(stale):
        print(f"{key}: STALE baseline entry (remove after fixing the example)")
    print("Code examples: " + ", ".join(f"{name.lower()}={count}" for name, count in counts.items()))
    return bool(counts["FAIL"] or stale)


if __name__ == "__main__":
    raise SystemExit(main())
