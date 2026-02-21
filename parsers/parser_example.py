"""Parser for Christian Voices joke emails."""

from .email_data import EmailData, JokeData

from . import register_parser

def _can_be_parsed_here(email: EmailData) -> bool:
    """
    Check if this parser can handle the email based on the From header.
    
    Args:
        from_header (str): The raw From: header value (without "From: " prefix)
        
    Returns:
        bool: True if the email appears to be from example@example.com, False otherwise
    """
    return "example@example.com" in email.from_header


@register_parser(_can_be_parsed_here)
def parse(email: EmailData) -> list[JokeData]:
    """
    Parse email format to extract jokes.
    
    This parser identifies jokes from "example@example.com".
    
    Parameters
    ----------
    email : EmailData
        Email to parse
        
    Returns
    -------
    list[JokeData]
        List of extracted jokes in JokeData.
    """
    # storage for all the jokes that are collected. This is the return variable
    jokes = []

    # Initialize results
    # Get the From header value (as required by the interface)
    joke: JokeData
    joke_submitter = email.from_header
    joke_title = ''
    joke_text = ''

    # Split into lines for processing
    lines = []
    if len(email.html) > 0:
        lines = email.html.split('\n')
    else:
        lines = email.text.split('\n')
    
    # State machine to process the content
    # We'll iterate through lines looking for the HUMOR section
    i = 0
    
    # State machine states:
    # 0: Initial state, looking for HUMOR line
    # 1: Found HUMOR, looking for title (next non-blank line)
    # 2: Collecting joke content until <>< delimiter
    state = 0

    while i < len(lines):
        line = lines[i]
        
        match state:
            case 0:  # Looking for EXAMPLE line
                # HUMOR line is exactly "HUMOR"
                if line.startswith("EXAMPLE"):
                    state = 1
                i += 1
                
            case 1:  # Next non-blank line is the title
                if not line:  # Skip blank lines
                    i += 1
                    continue
                if len(line) > 5:
                    joke_title = line.title()
                    i += 1
                else:
                    joke_title = ""  # Line too short, no title
                
                # Start collecting joke content from next line
                state = 2
                # Continue processing this line in next state
                
            case 2:  # Collecting joke content until <>< delimiter
                # Check if this line starts the delimiter "<>< "
                if line.startswith("<>< "):
                    # Finalize and save the joke
                    if joke_text:
                        jokes.append(JokeData(text=joke_text.strip(), submitter=joke_submitter, title=joke_title))

                    # for this parser, we always no more than one joke, so we are done
                    joke_text = ""
                    break
                else:
                    # Add line to current joke content
                    if line.strip() and not (line.startswith("…") or line.startswith(".")):
                        joke_text += line + "\n\n"
                
                i += 1
    
    # If no jokes were found, return empty list
    return jokes
