# Diagnosis, cues and evidence from students

What is described here as observed comes from one course's computer exam in
Python (218 questions in 21 banks, November 2026) and from writing a set of
diagnostic quizzes in cryptography. It is experience, not general findings. The report on
the exam: repository `dbosk/intropy`, branch `datorprov-rapport`,
`adm/datorprov/rapport/`.

## Contents

- One quiz before and after the lecture
- Designing a diagnosing question
- Cues
- Briefs for the reviewers
- Hard or ambiguous?
- Two versions
- Quizzes as research data

## One quiz before and after the lecture

The same quiz is taken before the lecture, without preparing, and again until
everything is right. The first attempt tells the teacher what to spend time on
and the student what to ask about.

- The quiz text says this, and that a wrong first answer costs nothing.
- Offer "I don't know" on each statement: "Choose it if you would only be
  guessing." It counts as not right, but separates not knowing from a
  misconception.
- Everything the quiz asks, terms included, is taught in the lecture or notes.
- Feedback is a hint and where to read more, the same before and after the
  lecture, so nothing has to be switched over.
- The questions are final before the first student opens the quiz.
- Suggest that students note a short motivation for each answer, to compare
  with at the next attempt.
- Rather than locking material, ask in an ungraded question whether the
  student prepared.
- Before the lecture, summarise only first attempts, per statement, without
  names. The final attempts say nothing: everybody ends at 100%.

## Designing a diagnosing question

Start from the topic's critical aspects (`variation-theory`), one question per
aspect. For each question write down, before any student answers:

- a stable id that doesn't change with the order; match by id, never by
  number, since an export can number the questions differently;
- the aspect, which the stem must not name;
- per false statement: the misconception, its source, and the share expected
  to get it wrong, as an interval.

A statement that nearly nobody gets wrong on the first attempt diagnoses
nothing. Reconsider it for the next round.

When students have a tool at hand (a terminal, a search engine), ask what the
question still measures. "What does this program print?" becomes copy, paste
and run. Ask instead which version is right for *every* input, or why the
output is as shown.

## Cues

`scripts/check_cues.py` reads the form of the options only and compares each
guessing rule with keys placed at random. A flag is a reason to look: with this
many rules, chance alone flags one now and then. For very few questions, hardly
anything can stand out.

Patterns seen, beyond those the program tries:

- the key is the option closest to all the others, because each distractor is
  the key with one error; a vote line by line then rebuilds it;
- the one option in the course's own style is the key: a distractor may break
  the style only in the aspect being tested;
- one question's text answers another question, or gives a list that another
  asks for;
- the stem's own example rules out all options but one;
- a wrong explanation suggests the very experiment that refutes it.

**Repairs create cues.** "The key must not be the longest option", applied
question by question, gave banks where the key was never the longest nor the
shortest, leaving a guess between two. Measure per quiz after each repair.

## Briefs for the reviewers

Use reviewers who did not write the questions, and don't give them your
conclusions.

1. **Correctness.** Solve every question before seeing the key. Run or
   calculate what can be run. Report every statement that a knowledgeable
   student could defend the other way, with the reading that makes it so.
2. **Beat the quiz.** Find the key *without* the knowledge asked for: from
   form, from other questions, from the stem's example, or with the tools
   that students have. Report how each was found.
3. **Coverage.** For each question, name the slide or section that teaches
   it, its terms included. Report what has none.

A claim that a question is right or wrong is a hypothesis until checked
against the live version. Checking an old export once gave the wrong answer.

## Hard or ambiguous?

After the first attempts, a low share right is a reason to read the question
again, not proof of a flaw. For each such question:

1. List the most common wrong answers, not only the share right.
2. Look for a second reading of the stem under which that answer is right.
3. Check whether the answer hinges on a definition nobody was given.
4. Give the teacher both readings, and let them decide.

Change nothing in a quiz that students have started; the change goes into the
next round.

## Two versions

Two versions of a question test the same aspect and the same misconceptions
statement by statement, in different settings. A retake can then meet the
other version. Variants that change the reasoning are different questions,
not versions. Compare the answers statement by statement before treating the
versions as equally hard.

The draw needs Classic question groups, or New Quizzes item banks made by hand
(SKILL.md, "True, False or I don't know"). Test it with student attempts in a
sandbox. In New Quizzes, also look at "build on last attempt": it keeps the
earlier answers, and it can only be changed in the web interface.

## Quizzes as research data

- Settle information, consent and data protection before the first attempt.
- Freeze questions, predictions and planned analysis in a commit of its own;
  record later deviations separately.
- Never put student data, or counts from a running round, in a public
  repository.
- Decide the smallest group that is reported. Below it, a text may say that
  something was seen in the data, without saying how many, and the number must
  not be possible to compute from other numbers.
