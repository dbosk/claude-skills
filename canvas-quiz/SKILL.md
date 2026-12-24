---
name: canvas-quiz
description: |
  Write, review and test Canvas LMS quizzes kept as JSON files, in any course:
  diagnostic quizzes before a lecture, mastery quizzes that are retaken until
  right, exams and question banks. Use proactively when: (1) creating, editing
  or reviewing a quiz JSON file or a quiz question, or designing questions for
  a topic before they are JSON, (2) the user asks for quiz questions,
  distractors, hints or feedback, (3) reviewing quality, redundancy, ambiguity,
  or cues that give the answer away, (4) the user mentions Canvas quiz, New
  Quizzes, Classic Quizzes, question bank, item bank or INL1Quiz, (5) judging
  questions from students' first attempts, or using quiz answers as research
  data. Covers the JSON structure, question design, diagnosis, cues, feedback,
  review and validation.
---

# Canvas Quiz Authoring

## Overview

Write and review Canvas quizzes stored as JSON files and pushed with
`canvaslms`. **The course's own rules come first**: read the project's
`CLAUDE.md` for the purpose of its quizzes, file names, scoring, retakes,
number of questions, language and push targets. Where it is silent, ask or
follow the course's existing quizzes; the numbers in this skill are defaults.

Settle the purpose before writing, since it decides the rest:

| Purpose | What follows |
|---|---|
| Diagnosis before teaching | Wrong answers are wanted: each shows a misconception. Offer "I don't know". |
| Mastery, retaken until right | Feedback gives a hint, never the key; the teaching covers all that is asked. |
| Exam | One flawed question can decide a grade: run and review everything. |

One quiz can serve the first two purposes. For that case, for cues, reviews,
first attempts and research, read `references/diagnosis-and-cues.md`.

## Up-to-Date Format Reference

The `canvaslms` CLI provides canonical, up-to-date JSON examples. Run these
to get the latest format (always in sync with the tool):

```bash
canvaslms quizzes create --example      # Full quiz envelope + all settings
canvaslms quizzes items add --example   # All question types with examples
```

These show every supported question type (`choice`, `multi-answer`, `matching`,
`true-false`, `ordering`, `rich-fill-blank`, `essay`, `file-upload`,
`formula`) with correct `scoring_data` structure for each.

## JSON Structure

### Quiz Envelope

```json
{
  "quiz_type": "new",
  "settings": {
    "title": "<Quiz title>",
    "instructions": "<HTML instructions>",
    "...other settings..."
  },
  "items": [ ]
}
```

Copy `settings` from an existing quiz in the same course and change what
differs (`settings.title`, the instructions). For a new course, start from
`references/quiz-settings.json` and replace every `<REPLACE ...>`. Those are
settings for a **mastery quiz**: unlimited attempts, 100% to pass, feedback
shown. An exam needs at least one attempt, a time limit, dates, its own
grading, and no feedback shown until everybody has finished.

### Multi-Answer Question (primary format)

```json
{
  "position": 1,
  "points_possible": 1.0,
  "entry": {
    "title": "Short Descriptive Title",
    "item_body": "<p>Check all statements that are true about [topic].</p>",
    "interaction_type_slug": "multi-answer",
    "scoring_algorithm": "AllOrNothing",
    "properties": {
      "shuffle_rules": {
        "choices": {
          "to_lock": [],
          "shuffled": false
        }
      }
    },
    "interaction_data": {
      "choices": [
        {
          "position": 1,
          "item_body": "<p>Statement text here.</p>"
        }
      ]
    },
    "scoring_data": {
      "value": [1, 3, 5]
    }
  }
}
```

**Critical**: `scoring_data.value` lists the correct choices, either by
**position** (1-indexed) or by the choices' `id`. Every value must match a
choice in `interaction_data.choices`.

### Matching Question (for format variety)

```json
{
  "position": 1,
  "points_possible": 1.0,
  "entry": {
    "title": "Match Properties",
    "item_body": "<div>Match terms with definitions.</div>",
    "interaction_type_slug": "matching",
    "scoring_algorithm": "DeepEquals",
    "properties": {
      "shuffle_rules": {
        "questions": { "shuffled": false }
      }
    },
    "interaction_data": {
      "answers": ["Definition A", "Definition B"],
      "questions": [
        { "item_body": "Term A" },
        { "item_body": "Term B" }
      ]
    },
    "scoring_data": {
      "value": {
        "<uuid-for-term-A>": "Definition A",
        "<uuid-for-term-B>": "Definition B"
      },
      "edit_data": {
        "matches": [
          {
            "answer_body": "Definition A",
            "question_id": "<uuid-for-term-A>",
            "question_body": "Term A"
          }
        ],
        "distractors": []
      }
    }
  }
}
```

Generate fresh v4 UUIDs for each `question_id`. Ensure `scoring_data.value`
maps each UUID to the correct answer and `edit_data.matches` mirrors the
mapping.

### True, False or "I don't know" per Statement

To see what students think about each statement, let them answer each one.
Two formats, both all or nothing:

- **New Quizzes, matching**: the statements are the `questions`, and
  `answers` is `["True", "False", "I don't know"]`; the last goes in
  `distractors`. The statements are shown as plain text, so code markup
  appears literally.
- **Classic Quizzes, dropdowns** (`multiple_dropdowns_question`): one list
  item per statement in `question_text`, each ending with its own blank,
  `[s1]`, `[s2]`, and three `answers` per `blank_id`, the right one with
  `answer_weight` 100. Check in a sandbox how partly right answers are scored.

Choose Classic when each student should be given one of several versions at
random: a question group (`{"group": {"pick_count": 1, ...}, "questions":
[...]}`) does that from a file. In New Quizzes it takes item banks made by
hand. Classic has no ordering questions. `validate_quiz.py` only reads New
Quizzes; `check_cues.py` reads both.

### Feedback

`entry.feedback` holds HTML for `neutral` (always shown), `correct` and
`incorrect`; `entry.answer_feedback` holds a text per option. Students see
them only if `result_view_settings.display_item_feedback` is `true`, which the
settings copied from an older quiz may not have.

- Write what to think about, how to try it yourself, and where in the course
  to read. Check each pointer against a real heading.
- When the quiz is retaken, never name the key. With true and false
  statements, a mark or a text on one statement gives its answer away, so give
  one hint per question.
- Check in the student view that nothing more than intended is shown.
- `canvaslms quizzes export --importable` leaves out both feedback fields, so
  don't make such an export the source file. `answer_feedback` belongs to
  choice ids: give the choices an `id`, and check the texts after a push.

## Question Design Principles

### Number of Questions

Default 6-8, covering different aspects of the topic. Time it with somebody
who hasn't seen it when time matters.

### Cognitive Levels (aim for a mix)

1. **Definitional**: Match terms with definitions
2. **Mechanical**: Steps, calculations, verification
3. **Conceptual**: What a property guarantees, implications
4. **Applied**: Concrete scenario, what happens?
5. **Analytical**: Why does X work / not work?

### Terms and Definitions

- No answer may hinge on a definition that the course doesn't give. Either the
  stem states it, or the teaching covers it.
- In a quiz taken before the lecture, the terms may be new. That is fine when
  the lecture and notes teach them: "I don't know" is then a useful answer.
  List the terms the quiz uses and check each against the material.
- An example in the stem teaches the domain too. Several examples must not
  share a property that the general case lacks. The limit: if varied examples
  would rule out everything but the key, keep one example.
- When options use names from the stem, the question says what each name
  stands for in the result asked for.

### Distractor Design

Each false statement targets **one specific misconception**, with its source
(a study, earlier answers, or marked as assumed):

- "A longer key protects a password that is easy to guess" (confuses the
  strength of the method with the strength of the secret)
- "Correlation in a large sample shows the cause" (confuses certainty with
  causation)

Avoid obviously wrong distractors, and options that refer to other options
when the order is shuffled.

#### Worked Example: Scenario-Based Distractors

An applied question where the most common error is one specific mix-up:

> **Stem**: *A key has 128 bits, chosen at random. An attacker learns 96 of
> them. Which of these is/are true?*
>
> 1. "The attacker can find the key by trying about 2^32 keys." -- **True.**
>    128 - 96 = 32 unknown bits.
> 2. "The attacker can find the key by trying about 2^96 keys." -- **False.**
>    Confuses the *known* bits with the *unknown* ones.
> 3. "The attacker has the key without trying any." -- **False.**
>    Overreaction: most of the key isn't all of it.
> 4. "The key is as secure as before, since it was random." -- **False.**
>    Takes a property of how the key was made for a property of what is left.

**Notes:**
- `multi-answer` with `AllOrNothing` works for one or several right choices.
- "is/are" in the stem avoids revealing how many are right.

### True/False Ratio

For "check all that are true", 55-75% true choices per question is the default
(e.g. 5 of 8), which avoids both "tick everything" and "everything is a
trick". It doesn't hold for statements that are answered one by one with a
true/false menu. In both cases **vary the number of true statements between
questions**: a rule applied to every question becomes a cue of its own.

### Cues: Check the Whole Quiz, Not One Question

A cue is a pattern over all questions: the key is often the longest option,
or the first, or false statements say "always". Measure it:

```bash
python3 ~/.claude/skills/canvas-quiz/scripts/check_cues.py <quiz.json|design.md> ...
```

It tries simple guessing rules on the whole quiz and compares them with
chance. Never repair with a rule per question ("the key is never the
longest"), which creates the opposite cue; change some questions and measure
again. Also read the questions in order: one must not answer another.

### Contrast Pairs (Variation Theory)

Include choice pairs differing in one critical aspect:

- TRUE: "If you instead get the file's checksum from the author in person, you
  notice that the file was replaced on the way"
- FALSE: "If you get the checksum from the same page as the file, you notice
  that the file was replaced on that page"

The critical aspect: what matters is *where the checksum comes from*.

### Stems Must Not Point Out the Critical Aspect (Variation Theory)

When the quiz measures whether students *discern* an aspect, the stem must
not name that aspect — the assessment principle of variation theory
(Marton, *Necessary Conditions of Learning*, ch. 4: "the questions should
not point out the relevant aspects of the problem to be solved, as this is
exactly what the students are supposed to find out (discern)", p. 91; see
also p. 89).

- **BAD stem**: "In the program below, the same five lines appear three
  times — once per room. What is the best improvement?" (the stem discerns
  the repetition for the student, who then only acts on it)
- **GOOD stem**: "What is the best improvement of the program below?"
  (seeing the repetition is the task)

In practice:

- Present phenomena and behaviours — a printout to predict, a crash to
  explain, wrong output where something else was expected — never the
  cause or the aspect behind them.
- Choices necessarily name aspects; there the student's task becomes
  judging the named claims against the code. Prefer distractors that
  *mistake the aspect* (comment the repeated blocks, rename variables per
  block) over transparently silly ones — this composes with the
  misconception rule under Distractor Design: the stem hides the aspect,
  each distractor embodies a wrong discernment of it.
- Watch for leaks via helpful phrasing: "which line is clearest *for the
  user*" names the usability aspect; "which line is the best option" does
  not.

### Matching Distractors

Matching questions can include extra answers that don't match any term. Add
them to the `answers` array and the `distractors` list in `edit_data`:

```json
"interaction_data": {
  "answers": ["Stockholm", "Oslo", "Copenhagen", "Helsinki", "Berlin"],
  "questions": [
    { "id": "q1", "item_body": "Sweden" },
    { "id": "q2", "item_body": "Norway" }
  ]
},
"scoring_data": {
  "edit_data": {
    "matches": [ ... ],
    "distractors": ["Berlin"]
  }
}
```

### Format Variety

Include at least one non-multi-answer question per quiz. Available types:
- `multi-answer` with `AllOrNothing` — "select all true" (primary)
- `matching` with `DeepEquals` — match terms to definitions
- `choice` with `Equivalence` — single correct answer from choices
- `true-false` with `Equivalence` — true/false statement
- `ordering` with `DeepEquals` — arrange items in correct order

Run `canvaslms quizzes items add --example` for JSON examples of each type.

## Redundancy Analysis

### Within a Quiz

1. Do multiple questions test the **same definitional knowledge** in different
   formats? (Redundant unless testing genuinely different aspects.)
2. Is the same property tested in more than two questions? (Likely redundant.)
3. Do questions describe the same procedure? (Acceptable only if testing
   different aspects of it.)

### Across Quizzes (when students take several)

1. Does a quiz include content from another topic's quiz?
2. Are the same examples reused without new insight?

### Acceptable Overlap

- Different cognitive levels (definition vs application)
- Different aspects of the same concept or procedure
- Progression (general concept early, specific nuance later)

## Validation

After editing quiz JSON, **always** run the validation script:

```bash
python3 ~/.claude/skills/canvas-quiz/scripts/validate_quiz.py <quiz-file.json>
```

To validate multiple files:

```bash
python3 ~/.claude/skills/canvas-quiz/scripts/validate_quiz.py path/to/quizzes/*.json
```

The script checks: valid JSON, required fields, scoring data consistency,
true/false ratios, and prints a per-question summary. Then run
`check_cues.py` (above).

What no script finds:

- **Run what can be run.** Every key, distractor and claim in the feedback
  that a program or calculation can settle is run, not judged by reading.
- **Two kinds of independent review.** One reviewer checks that the key is
  right and unambiguous. Another tries to *beat* the quiz: to find the key
  without the knowledge asked for. Repeat after a rework, since new questions
  have new defects.
- **The teacher decides.** Give them a short list of what to look at first
  and why, not only the finished quiz: a draft that reads well is easily
  approved.
- **Look at the real quiz in the student view.** An export doesn't show how
  Canvas displays it; New Quizzes has shown code markup in the statements of
  matching questions as plain text.

## Push Workflow

Use the project's own targets where it has them (`make push-...`; see its
`CLAUDE.md`), otherwise:

```bash
canvaslms quizzes edit -c "$COURSE" -f quiz.json                  # settings
canvaslms quizzes edit -c "$COURSE" -f quiz.json --replace-items  # and questions
```

- **Never replace questions once a student has made an attempt.**
- Read the output and export the quiz again: Canvas can reject a question
  while the command still exits with status 0.
- Rehearse in a sandbox course first (`canvas-course-repo` skill).
- Keep unpublished keys and all student data out of public repositories.

## Resources

| File | Content |
|------|---------|
| `scripts/validate_quiz.py` | Validates quiz JSON structure and scoring data |
| `scripts/check_cues.py` | Tries guessing rules on whole quizzes, JSON or Markdown design, against chance |
| `references/quiz-settings.json` | Settings to start from: unlimited retakes, all or nothing |
| `references/diagnosis-and-cues.md` | Diagnostic quizzes retaken until right, cues, reviewer briefs, "hard or ambiguous?", two versions, quizzes as research data |
