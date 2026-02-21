# PARSER GUIDELINES (DO NOT DELETE)
## Sanderson mailing list

- [ ] Text format is preferred
- [x] HTML format is preferred

- What to do if preferred format is empty?
- [ ] Use other format
- [x] return empty list (e.g. `[]`)

- How many jokes are expected?
- [ ] Only one
- [ ] Specific number:
- [x] Multiple, but no specific number

- Expression to match this parser: `"aardvark@illinois.edu" in email.from_header.lower()`

- [ ] Yes use `email.subject_header` for the title
- [x] No don't use `email.subject_header` for the title

- The the start of joke marker (SOJ) is a line that starts with
  - `********************` (20x'*')
  - `Mikey's Funnies:`
  - `A Joke A Day:`
  - `The Good Clean Fun List:`
  - `A Joke A Day!`
  - `Mikeyâs Funnies:`

- [x] The rest of the text is the joke text, until you see another SOJ.

- The end of file marker (EOF) is a line that
  - starts with `Steve Sanderson`
- When the EOF occurs, ignore the remainder of the email.

- [ ] Yes include the markers in the joke
- [x] No don't include the markers in the joke

- Are the paragraphs line wrapped, or one long line?
- [x] Yes - concatenate multiple non-blank lines together into one long line; preserve blank lines between paragraphs.
- [ ] No - insert a blank line between every non-blank line (each like is always a full paragraph).

- [x] Yes reduce multiple consecutive blank lines to one blank line
- [ ] No don't reduce multiple consecutive blank lines to one blank line

## Additional Info
none
