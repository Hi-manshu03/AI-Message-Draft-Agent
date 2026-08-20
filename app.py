import chainlit as cl

from chainlit.input_widget import Select

from agent import (
    generate_draft,
    critique_draft,
    revise_draft
)



# CHAT START


@cl.on_chat_start
async def start():

    # Application settings
    await cl.ChatSettings(
        [
            Select(
                id="Tone",
                label="Message Tone",
                values=[
                    "Formal",
                    "Professional",
                    "Friendly",
                    "Casual",
                    "Apologetic"
                ],
                initial_index=0,
                description="Choose the tone for your final message."
            )
        ]
    ).send()

    # Welcome message
    await cl.Message(
        content="""
# ✉️ AI Message Draft Agent

Welcome! To the World of Emails/Messages, any Email/Message you want we have.

### How it works

**1️⃣ Draft**  
I create an initial version of your message.

**2️⃣ Critique**  
I evaluate the draft for:
- Clarity
- Tone
- Politeness
- Completeness

**3️⃣ Revision**  
I improve the draft using the critique.

**4️⃣ Final Message**  
You receive the polished version.

---

### Example

> Ask my professor for two extra days to submit my assignment because I was unwell.

Choose your preferred **tone** from the settings and send your instruction below.
"""
    ).send()



# MAIN AGENT WORKFLOW


@cl.on_message
async def main(message: cl.Message):

    user_instruction = message.content.strip()

    if not user_instruction:
        await cl.Message(
            content="Please tell me what you want to communicate."
        ).send()
        return

    # Get selected tone
    settings = cl.user_session.get("chat_settings") or {}

    tone = settings.get("Tone", "Formal")

    # Processing status
    status = await cl.Message(
        content="**Starting AI message workflow...**"
    ).send()

    try:

        
        # STEP 1 — DRAFT
        

        async with cl.Step(
            name="Draft Generation",
            type="llm",
            default_open=True
        ) as step:

            step.input = user_instruction

            draft = await cl.make_async(
                generate_draft
            )(
                user_instruction,
                tone
            )

            step.output = draft

        await cl.Message(
            content=f"""
### First Draft

{draft}
"""
        ).send()

    
        # STEP 2 — critique is been asigned in this section
        
        

        async with cl.Step(
            name="🔍 Self-Critique",
            type="llm",
            default_open=True
        ) as step:

            step.input = draft

            critique = await cl.make_async(
                critique_draft
            )(draft)

            step.output = critique

        await cl.Message(
            content=f"""
### AI Critique

{critique}
"""
        ).send()

        
        # STEP 3 — REVISION


        async with cl.Step(
            name="Revision",
            type="llm",
            default_open=True
        ) as step:

            step.input = critique

            final_message = await cl.make_async(
                revise_draft
            )(
                user_instruction,
                tone,
                draft,
                critique
            )

            step.output = final_message

        
        # FINAL RESULT
        

        await cl.Message(
            content=f"""
#  Final Revised Message

{final_message}

---

**Tone:** `{tone}`

The message was generated through the
**Draft → Critique → Revision** workflow.
"""
        ).send()

        # Update status
        status.content = "**Message generation completed successfully.**"
        await status.update()

    except Exception as e:

        # Update status
        status.content = "**Message generation failed.**"
        await status.update()

        # Show error
        await cl.Message(
            content=f"""
### Something went wrong

**Error:**

`{str(e)}`
"""
        ).send()