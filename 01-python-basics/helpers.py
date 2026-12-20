def clean(text):
    return text.strip().lower()


def build_prompt(task, text):
    return f"{task}:\n\n{clean(text)}"
