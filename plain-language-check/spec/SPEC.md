# Score text for plain language (reading grade, long sentences, long words) so content is readable for more people

## Goal

Flesch reading ease, Flesch-Kincaid grade, average sentence length, and a list of sentences over 25 words, for a text or Markdown file.

Verified by: Simple fixture scores grade < 6; dense fixture scores grade > 14 and its 40+ word sentence is listed.

## Steps

1. Run `python3 code/readability.py page.md`.
2. Split flagged sentences, swap long words for short ones, use lists.
3. Aim for grade 8 or lower for public content.

## Edge cases

- Markdown syntax, code blocks and URLs are stripped first.
- Syllable counting is approximate (English only).

## Don'ts

- Don't chase the score at the cost of accuracy; technical terms can stay if defined.
