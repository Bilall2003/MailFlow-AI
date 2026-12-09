
from transformers import logging, pipeline

logging.set_verbosity_error()

summar_pipeline = pipeline(
    "summarization",
    model="sshleifer/distilbart-cnn-6-6",
    device=-1
)


def summ_model(text_input):

    if not text_input or not text_input.strip():
        return "Nothing to Summarize..."

    # Count input tokens using BART tokenizer
    input_tokens = len(
        summar_pipeline.tokenizer.encode(
            text_input,
            add_special_tokens=False
        )
    )#len count total token

    # Maximum summary length = 50% of input tokens
    max_tokens = max(1, int(input_tokens * 0.5)) # 1 is least number

    # Generate summary
    output = summar_pipeline(
        text_input,
        max_new_tokens=max_tokens,
        do_sample=False,
        num_beams=4,
        repetition_penalty=1.2
    )

    return output[0]["summary_text"]
