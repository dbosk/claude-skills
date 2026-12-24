#!/usr/bin/env python3
"""
Check whether simple guessing rules find the key across a whole quiz.

A cue is a pattern over all questions of a quiz, not a property of one
question. Each rule below looks only at the form of the options, never at the
stem, and its result is compared with chance: the same number of keys, placed
at random within each question.

Reads:
  - New Quizzes JSON: multi-answer, choice, true-false, and matching questions
    whose answers are only true, false and (optionally) don't know;
  - Classic Quizzes JSON: multiple choice, multiple answers, true/false, and
    dropdowns with true, false and (optionally) don't know. From a question
    group, --version A takes the first question, B the second, and so on;
  - Markdown designs: a heading "### ID" or "**1.**" per question, versions
    marked "**A.**" and "**B.**", and one line "- T: ..." or "- F: ..." per
    statement (continuation lines are indented).

All true-false questions of a quiz are treated as one question, since a rule
can only show itself across several of them. Anything that can't be read is
listed as NOT CHECKED. The rules about words know English and Swedish.

Usage:
    check_cues.py [--version A|B|...] <quiz.json|design.md> [...]

Exit status: 2 if a file has no question that can be checked, otherwise 1 if
a rule stands out in some file, otherwise 0.
"""

import argparse
import html
import json
import random
import re
import sys

ROUNDS = 5000      # random placements; gives about +-0.6 points at 5 %
SEED = 1           # same answer every run
ALERT = 0.05       # flag a rule that chance matches at most this often
ABSOLUTE = re.compile(
    r"\b(no|not|never|always|only|every|all|impossible|nobody|nothing|cannot|"
    r"inte|ej|aldrig|alltid|bara|endast|varje|alla|omöjligt|ingen|inget|inga|"
    r"ingenting)\b|n't\b", re.IGNORECASE)
CONDITION = re.compile(r"(if|om)\s", re.IGNORECASE)
TRUE = {"true", "sant"}
FALSE = {"false", "falskt"}


def plain(fragment):
    """Return the text of an HTML fragment, without its tags"""
    text = html.unescape(re.sub(r"<[^>]+>", " ", str(fragment)))
    return " ".join(text.replace("\u2019", "'").split())


def label(answer):
    """Return True or False for such a label, None for any other answer"""
    text = plain(answer).lower()
    return True if text in TRUE else False if text in FALSE else None


def is_menu(answers):
    """Return whether answers are true, false and at most one more"""
    labels = [label(a) for a in answers]
    return True in labels and False in labels and len(labels) <= 3


def choice_id(choice, position):
    """Return every name by which scoring_data may refer to a choice"""
    return {choice.get("id"), choice.get("position", position)} - {None}


def read_entry(entry):
    """Return [(text, is_true)] for a quiz entry, or None if unsupported"""
    kind = entry.get("interaction_type_slug")
    data = entry.get("interaction_data", {})
    value = entry.get("scoring_data", {}).get("value")
    if kind in ("multi-answer", "choice"):
        keys = value if isinstance(value, list) else [value]
        return [(plain(c["item_body"]),
                 any(k in choice_id(c, i) for k in keys))
                for i, c in enumerate(data.get("choices", []), 1)]
    if kind == "true-false":
        return [(plain(entry.get("item_body", "")),
                 value is True or label(value) is True)]
    if kind == "matching":
        if not is_menu(data.get("answers", [])):
            return None
        matches = entry["scoring_data"].get("edit_data", {}).get("matches", [])
        return [(plain(m["question_body"]),
                 label(m["answer_body"]) is True)
                for m in matches]
    return None


def read_classic(question):
    """Return [(text, is_true)] for a Classic question, None if unsupported"""
    kind = question.get("question_type")
    answers = question.get("answers", [])
    if kind in ("multiple_choice_question", "multiple_answers_question"):
        return [(plain(a.get("answer_html") or a.get("answer_text", "")),
                 a.get("answer_weight", 0) > 0) for a in answers]
    right = {a.get("blank_id"): a.get("answer_text", "") for a in answers
             if a.get("answer_weight", 0) > 0}
    body = question.get("question_text", "")
    if kind == "true_false_question":
        return [(plain(body), label(right.get(None, "")) is True)]
    if kind != "multiple_dropdowns_question":
        return None
    statements, start = [], 0
    for blank in re.finditer(r"\[(\w+)\]", body):
        name = blank[1]
        menu = [a["answer_text"] for a in answers if a.get("blank_id") == name]
        if not is_menu(menu):
            return None
        # The statement is what precedes the menu in its own list item or line
        text = re.split(r"<(?:li|p|br|td|div)\b[^>]*>",
                        body[start:blank.start()])[-1]
        statements.append((plain(text), label(right.get(name, "")) is True))
        start = blank.end()
    return statements


def classic_entries(quiz, version):
    """Yield (question, type), one question from each group"""
    index = ord(version) - ord("A")
    for question in quiz["questions"]:
        if "group" in question:
            pool = question.get("questions", [])
            question = pool[index] if index < len(pool) else {}
        yield read_classic(question), question.get("question_type")


def read_json(path, version="A"):
    """Return (questions, skipped) from a quiz file"""
    with open(path, encoding="utf-8") as file:
        quiz = json.load(file)
    if "questions" in quiz:
        entries = classic_entries(quiz, version)
    else:
        entries = ((read_entry(item.get("entry", {})),
                    item.get("entry", {}).get("interaction_type_slug"))
                   for item in quiz.get("items", []))
    questions, skipped, single = [], [], []
    for number, (statements, kind) in enumerate(entries, 1):
        if not statements:
            skipped.append(f"{number} ({kind})")
        elif len(statements) == 1:
            single.extend(statements)
        else:
            questions.append((f"{number}", statements))
    if len(single) == 1:
        skipped.append("the only true-false question")
    elif single:
        questions.append(("true-false", single))
    return questions, skipped


def read_markdown(path, version):
    """Return (questions, skipped) from a design with T and F statements"""
    questions, name, in_version, in_statement = [], None, True, False
    with open(path, encoding="utf-8") as file:
        for line in file.read().splitlines():
            heading = re.match(r"### (\S+)|\*\*(\d+)\.\*\*", line)
            mark = re.match(r"\*\*([A-Z])\.\*\*", line)
            statement = re.match(r"- ([TF]): (.*)", line)
            if heading:
                name, in_version = heading[1] or heading[2], True
                questions.append((name, []))
                in_statement = False
            elif line.startswith("## "):
                name, in_statement = None, False
            elif mark:
                in_version, in_statement = mark[1] == version, False
            elif statement and name and in_version:
                questions[-1][1].append((statement[2], statement[1] == "T"))
                in_statement = True
            elif in_statement and line.startswith("  "):
                text, key = questions[-1][1][-1]
                questions[-1][1][-1] = (f"{text} {line.strip()}", key)
            else:
                in_statement = False
    return ([q for q in questions if q[1]],
            [f"{name} (no statement read)" for name, found in questions
             if not found])


def extreme(best):
    """Return a rule that marks the longest or shortest, none if tied"""
    def rule(texts):
        length = best(map(len, texts))
        marks = [len(t) == length for t in texts]
        return marks if sum(marks) == 1 else [False] * len(texts)
    return rule


def other_than(*rules):
    """Return a rule that marks what none of the rules marks"""
    return lambda texts: [not any(marks)
                          for marks in zip(*(rule(texts) for rule in rules))]


LONGEST, SHORTEST = extreme(max), extreme(min)
RULES = {
    "only the longest is true": LONGEST,
    "only the shortest is true": SHORTEST,
    "all but the longest are true": other_than(LONGEST),
    "all but the shortest are true": other_than(SHORTEST),
    "neither longest nor shortest": other_than(LONGEST, SHORTEST),
    "only the first is true":
        lambda texts: [i == 0 for i in range(len(texts))],
    "only the last is true":
        lambda texts: [i == len(texts) - 1 for i in range(len(texts))],
    "all are true": lambda texts: [True] * len(texts),
    "all are false": lambda texts: [False] * len(texts),
    "absolute or negated is false":
        lambda texts: [not ABSOLUTE.search(t) for t in texts],
    "starts with If (Om) is true":
        lambda texts: [bool(CONDITION.match(t)) for t in texts],
}


def score(guesses, keys):
    """Return (statements right, whole questions right)"""
    right = sum(g == k for gs, ks in zip(guesses, keys)
                for g, k in zip(gs, ks))
    return right, sum(gs == ks for gs, ks in zip(guesses, keys))


def check(questions):
    """Print each rule against chance; return the rules that stand out"""
    keys = [[key for _, key in statements] for _, statements in questions]
    texts = [[text for text, _ in statements] for _, statements in questions]
    total = sum(map(len, keys))
    print(f"  {len(questions)} questions, {total} statements, "
          f"{sum(map(sum, keys))} true")
    rng = random.Random(SEED)
    placements = [[rng.sample(k, len(k)) for k in keys] for _ in range(ROUNDS)]
    print(f"  {'Rule':32}{'Statements':>12}{'Whole':>8}{'By chance':>11}"
          "  Questions solved")
    alerts = []
    for name, rule in RULES.items():
        guesses = [rule(t) for t in texts]
        found = score(guesses, keys)
        chance = [score(guesses, p) for p in placements]
        expected = sum(c[1] for c in chance) / ROUNDS
        # A rule stands out by whole questions or by single statements.
        # Counts that no placement changes (all true, all false) never do.
        often = min(sum(c[i] >= found[i] for c in chance) / ROUNDS
                    for i in (0, 1))
        solved = [q for (q, _), g, k in zip(questions, guesses, keys)
                  if g == k]
        flag = "  <-- CUE?" if often <= ALERT else ""
        if flag:
            alerts.append(name)
        print(f"  {name:32}{found[0]:>8}/{total:<3}{found[1]:>8}"
              f"{expected:>11.1f}  {' '.join(solved)}{flag}")
    return alerts


def main():
    """Check every file given and return the exit status"""
    parser = argparse.ArgumentParser(
        description="Test guessing rules against whole quizzes")
    parser.add_argument("files", nargs="+")
    parser.add_argument("--version", default="A",
                        help="version to read, where questions have several")
    args = parser.parse_args()
    status = 0
    for path in args.files:
        print(path)
        if path.endswith(".json"):
            questions, skipped = read_json(path, args.version)
        else:
            questions, skipped = read_markdown(path, args.version)
        if skipped:
            print(f"  NOT CHECKED: {', '.join(skipped)}")
        if not questions:
            print("  No question to check")
            status = 2
            continue
        if check(questions) and status == 0:
            status = 1
    print("A flag is a reason to look, not proof: with this many rules, chance"
          "\nalone"
          " flags one now and then. No flag doesn't show that there is no cue.")
    return status


if __name__ == "__main__":
    sys.exit(main())
