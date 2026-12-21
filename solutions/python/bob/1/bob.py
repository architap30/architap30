def response(hey_bob):
    text = hey_bob.strip()

    if not text:
        return "Fine. Be that way!"

    is_question = text.endswith("?")
    is_yelling = text.isupper()

    if is_question and is_yelling:
        return "Calm down, I know what I'm doing!"
    if is_question:
        return "Sure."
    if is_yelling:
        return "Whoa, chill out!"
    return "Whatever."