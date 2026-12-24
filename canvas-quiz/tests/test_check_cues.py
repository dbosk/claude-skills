"""Tests for check_cues.py, with invented quizzes that have a planted cue"""
import importlib.util
import json
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parents[1] / "scripts" / "check_cues.py"
spec = importlib.util.spec_from_file_location("check_cues", SCRIPT)
cues = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cues)


def quiz(tmp_path, questions, by_id=False):
    """Write a multi-answer quiz from [[(text, is_true), ...], ...]"""
    items = []
    for options in questions:
        choices = [{"item_body": f"<p>{text}</p>", "position": i}
                   for i, (text, _) in enumerate(options, 1)]
        if by_id:
            for choice in choices:
                choice["id"] = f"id-{choice['position']}"
        name = "id" if by_id else "position"
        value = [c[name] for c, (_, key) in zip(choices, options) if key]
        items.append({"entry": {
            "interaction_type_slug": "multi-answer",
            "interaction_data": {"choices": choices},
            "scoring_data": {"value": value}}})
    path = tmp_path / "quiz.json"
    path.write_text(json.dumps({"items": items}), encoding="utf-8")
    return str(path)


def planted_longest():
    """Eight questions where the key is always the longest option"""
    questions = []
    for number in range(8):
        options = [("short", False), ("shorter", False), ("tiny", False)]
        options.insert(number % 4, ("a much longer option", True))
        questions.append(options)
    return questions


@pytest.mark.parametrize("by_id", [False, True])
def test_planted_cue_is_flagged_and_others_not(tmp_path, by_id):
    questions, skipped = cues.read_json(
        quiz(tmp_path, planted_longest(), by_id))
    assert not skipped
    assert cues.check(questions) == ["only the longest is true"]


def test_keys_in_every_position_and_length_are_not_flagged(tmp_path):
    texts = ["a", "bb", "ccc", "dddd"]
    questions = [[(texts[(i + shift) % 4], i == key) for i in range(4)]
                 for key in range(4) for shift in range(4)]
    assert cues.check(cues.read_json(quiz(tmp_path, questions))[0]) == []


def test_all_true_is_not_a_cue_by_itself(tmp_path):
    questions = [[("same", True), ("size", True)]] * 6
    assert cues.check(cues.read_json(quiz(tmp_path, questions))[0]) == []


def test_true_false_menus_are_read_and_essays_reported(tmp_path):
    matches = [{"question_body": "One", "answer_body": "True"},
               {"question_body": "Two", "answer_body": "False"}]
    items = [{"entry": {
        "interaction_type_slug": "matching",
        "interaction_data": {"answers": ["True", "False", "I don't know"]},
        "scoring_data": {"value": {}, "edit_data": {"matches": matches}}}},
        {"entry": {"interaction_type_slug": "essay"}}]
    path = tmp_path / "quiz.json"
    path.write_text(json.dumps({"items": items}), encoding="utf-8")
    questions, skipped = cues.read_json(path)
    assert questions == [("1", [("One", True), ("Two", False)])]
    assert skipped == ["2 (essay)"]


def test_markdown_versions_and_continuation_lines(tmp_path):
    path = tmp_path / "design.md"
    path.write_text(
        "## Questions\n### 31\n**A.** Stem.\n- T: First\n  line.\n- F: No.\n"
        "\n**B.** Stem.\n- F: Other.\n\n## After\n- T: Not a statement.\n",
        encoding="utf-8")
    assert cues.read_markdown(path, "A")[0] == [
        ("31", [("First line.", True), ("No.", False)])]
    assert cues.read_markdown(path, "B")[0] == [("31", [("Other.", False)])]


def test_exit_status(tmp_path, monkeypatch, capsys):
    path = quiz(tmp_path, planted_longest())
    monkeypatch.setattr("sys.argv", ["check_cues.py", path])
    assert cues.main() == 1
    empty = tmp_path / "empty.md"
    empty.write_text("# Nothing\n", encoding="utf-8")
    monkeypatch.setattr("sys.argv", ["check_cues.py", str(empty)])
    assert cues.main() == 2
    assert "No question to check" in capsys.readouterr().out


def test_key_never_longest_nor_shortest_is_flagged(tmp_path):
    options = [("a", False), ("bbbb", True), ("ccc", False), ("dddddd", False)]
    questions = [options[i % 4:] + options[:i % 4] for i in range(10)]
    alerts = cues.check(cues.read_json(quiz(tmp_path, questions))[0])
    assert "neither longest nor shortest" in alerts


def test_equal_lengths_give_no_length_cue(tmp_path):
    questions = [[("one", True), ("two", False), ("six", False)]] * 8
    alerts = cues.check(cues.read_json(quiz(tmp_path, questions))[0])
    assert alerts == ["only the first is true"]


@pytest.mark.parametrize("word", ["always", "doesn\u2019t", "alltid"])
def test_true_false_questions_are_judged_together(tmp_path, word):
    items = [{"entry": {"interaction_type_slug": "true-false",
                        "item_body": f"It {word if i % 2 else 'often'} works",
                        "scoring_data": {"value": ["true", "false"][i % 2]}}}
             for i in range(12)]
    path = tmp_path / "quiz.json"
    path.write_text(json.dumps({"items": items}), encoding="utf-8")
    alerts = cues.check(cues.read_json(path)[0])
    assert "absolute or negated is false" in alerts


def test_classic_menus_and_groups(tmp_path):
    def version(first, second):
        answers = [{"answer_text": text, "blank_id": blank,
                    "answer_weight": 100 * (text == key)}
                   for blank, key in (("s1", "Sant"), ("s2", "Falskt"))
                   for text in ("Sant", "Falskt", "Vet inte")]
        return {"question_type": "multiple_dropdowns_question",
                "question_text": f"<p>Stem.</p><ul><li>{first} [s1]</li>"
                                 f"<li>{second} [s2]</li></ul>",
                "answers": answers}
    path = tmp_path / "quiz.json"
    path.write_text(json.dumps({"questions": [
        {"group": {}, "questions": [version("One", "Two"),
                                    version("Three", "Four")]},
        {"question_type": "essay_question"}]}), encoding="utf-8")
    assert cues.read_json(path, "A") == (
        [("1", [("One", True), ("Two", False)])], ["2 (essay_question)"])
    assert cues.read_json(path, "B")[0] == [
        ("1", [("Three", True), ("Four", False)])]


def test_unread_markdown_is_reported(tmp_path):
    path = tmp_path / "design.md"
    path.write_text("### 1\n- T: Yes.\n### 2\n* T: Not read.\n",
                    encoding="utf-8")
    assert cues.read_markdown(path, "A")[1] == ["2 (no statement read)"]
