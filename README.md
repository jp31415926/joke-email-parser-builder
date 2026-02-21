
1. Copy sample emails to emails/.
2. Run `./joke-extract.py jokes/ json_data/ emails/*.eml` which will generate a .json file in json_data/ for every email. Those are the email data you want to include in the prompt.
3. Update `parser-hints.md` with the details of how the AI can recognize the joke from the non-joke lines. Use parser-hints-dist.md as a template.
3. Prompt: "Read @parser-spec4.md and @parser-hints.md and construct a new parser. Examples of input data are located in `json_data/` in JSON format. Ask any questions you have before starting."


