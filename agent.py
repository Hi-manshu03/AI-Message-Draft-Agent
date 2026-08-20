import ollama

from prompt import(
    DRAFT_PROMPT,
    CRITIQUE_PROMPT,
    REVISION_PROMPT
)

MODEL = "llama3.1:8b"

def generate_draft(user_instruction, tone):
    prompt = DRAFT_PROMPT.format(
        user_instruction=user_instruction,
        tone = tone
    )
    response = ollama.chat(
        model = MODEL,
        messages=[
            {
            "role": "user",
            "content": prompt
            }
        ]
    )
    return response["message"]["content"]

def critique_draft(draft):
    prompt = CRITIQUE_PROMPT.format(
        draft = draft
    )
    response = ollama.chat(
        model = MODEL,
        messages = [
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    return response["message"]["content"]

def revise_draft(user_instruction, tone, draft, critique):

    prompt = REVISION_PROMPT.format(
        user_instruction=user_instruction,
        tone=tone,
        draft=draft,
        critique=critique
    )

    # for debuggin :::::::

    # print("\nDEBUG: Revision prompt length =", len(prompt))
    # print("DEBUG: Revision prompt is empty =", not prompt)

    # print("DEBUG PROMPT LENGTH:", len(prompt))
    # print("DEBUG MODEL:", repr(MODEL))
    # print("DEBUG USER INSTRUCTION:", repr(user_instruction))
    # print("DEBUG TONE:", repr(tone))
    # print("DEBUG DRAFT LENGTH:", len(draft))
    # print("DEBUG CRITIQUE LENGTH:", len(critique))

    response = ollama.chat(
        model = MODEL,
        messages = [
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]