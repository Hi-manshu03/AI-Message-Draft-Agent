DRAFT_PROMPT = """
    You are an expert email writer.
    
    Create a polished email based on the user's rough instruction.
    USER_INSTRUCTION: 
    {user_instruction}
    
    REQUESTED TONE:
    {tone}
    
    The email should be:
    
    - Clear
    - Appropriate for the requested tone
    - Polite
    - Complete
    
    Return only the frist draft of the email.
"""

CRITIQUE_PROMPT = """
    You are a strict email quality reviewer.
    Review the following email draft.
    
    Evalute it according to these four criteria:
    
    1. Clarity
    2. Tone
    3. Politeness
    4. Completeness
    
    Identity what could be improved.
    
    Do NOT rewrite the email.
    Only provide the critique.
    
    EMAIL DRAFT:
    {draft}

"""

REVISION_PROMPT = """
You are an expert email editor.

The user's original instruction was:

{user_instruction}

The requested tone is:

{tone}

Here is the first draft:

{draft}

Here is the critique:

{critique}

Create the final revised email.

Apply the useful suggestions from the critique while preserving
the user's original intent.

The final email must be:
- Clear
- Appropriate for the requested tone
- Polite
- Complete

Return ONLY the final email.
"""