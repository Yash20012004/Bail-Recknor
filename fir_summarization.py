from transformers import pipeline
import textwrap


def load_summarizer():
    """
    Load BART summarization model
    """
    return pipeline(
        "summarization",
        model="facebook/bart-large-cnn"
    )


def chunk_text(text, max_tokens=900):
    """
    Split long FIR text into manageable chunks
    """
    sentences = text.split(". ")
    chunks = []
    current_chunk = ""

    for sentence in sentences:
        if len(current_chunk) + len(sentence) < max_tokens:
            current_chunk += sentence + ". "
        else:
            chunks.append(current_chunk.strip())
            current_chunk = sentence + ". "

    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks


def summarize_fir(text):
    summarizer = load_summarizer()
    chunks = chunk_text(text)

    summaries = []

    for chunk in chunks:
        summary = summarizer(
            chunk,
            max_length=150,
            min_length=60,
            do_sample=False
        )[0]["summary_text"]

        summaries.append(summary)

    # Combine and re-summarize for coherence
    final_summary = " ".join(summaries)

    if len(final_summary.split()) > 200:
        final_summary = summarizer(
            final_summary,
            max_length=180,
            min_length=80,
            do_sample=False
        )[0]["summary_text"]

    return final_summary


if __name__ == "__main__":
    with open("fir_cleaned_text.txt", "r", encoding="utf-8") as f:
        fir_text = f.read()

    summary = summarize_fir(fir_text)

    print("\nFIR SUMMARY:\n")
    print(textwrap.fill(summary, width=90))

    with open("fir_summary.txt", "w", encoding="utf-8") as f:
        f.write(summary)

    print("\nFIR summary saved to fir_summary.txt")
