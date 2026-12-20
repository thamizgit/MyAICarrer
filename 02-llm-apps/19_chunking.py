# An embedding is a one vector for the whole text, so it's an average of everything in it.
## A 50 page PDF covers dozens of topics, so its single vector is similar to nothing specific.

## You split documents into chunks and embed each one, so a search can return the exact passage that answers the question.
## Strategies of chunking:
## Fixed Size (Every N words (or tokens), with some overlap) -> Best for: logs and unstructured text.
## Sentence Based (Group whole sentences upto a size limit) -> Articles and emails.
## Recursive (Split at sections, then paragraphs, then sentences) -> Markdown, HTML, mixed documents.
## Semantic (Start a new chunk when the next sentence's embedding is different) -> Highest quality, most expensive.

## Rule of thumb is 256 to 512 tokens per chunk, with about 50 tokens of overlap.
## Overlap matters because a sentence cut in a half at a boundary would lose its meaning.
## With overlap, the end of one chunk is repeated at the start of the next.

# Example of fixed size chunking:
def chunk_text(text, chunk_size = 250, overlap = 50):
    if overlap >= chunk_size: # overlap must be smaller than chunk_size, otherwise the chunks will be empty.
        raise ValueError(f"overlap ({overlap}) must be smaller than chunk_size ({chunk_size})")
    words = text.split() ## text.split() with no argument splits on whitespace, giving a list of words.
    chunks = []
    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        start += chunk_size - overlap # start jumps forward by chunk_size - overlap, not by chunk_size. That jump is what creates the overlap.
    return chunks

print(chunk_text("a b c d e f g h i j k l m n o p q r s t u v w x y z", chunk_size = 5, overlap = 2))

# Fixed size chunking can cut a sentence in half.
## Sentence based chunking keep sentences whole. It groups sentences until the next one would exceed the limit.
## Example of sentence based chunking:
def chunk_by_sentences(text, max_words = 200):
    sentences = text.replace("\n", " ").split(".")
    sentences = [s.strip() + "." for s in sentences if s.strip()]
    chunks = []
    current = []
    for sentence in sentences:
        if len(current) + len(sentence.split()) > max_words:
            chunks.append(" ".join(current))
            current = []
        current.append(sentence)
    if current:
        chunks.append(" ".join(current))
    return chunks



