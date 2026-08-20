from agent import generate_draft, critique_draft, revise_draft

def main():
    print("--------------------------------------------------")
    print("           AI EMAIL DRAFT AGENT")
    print("--------------------------------------------------")
    
    user_instruction = input(
        "\nWhat message do you want to write?\n"
    )
    tone = input("\nWhat tone would you prefer to response?"
                 "(formal/casual/apologetic/friendly)\n")
    print("\nGenerating frist draft....")
    
    draft = generate_draft(
        user_instruction,
        tone
    )
    
    print("\n---FIRST DRAFT ---")
    print(draft)
    
    print("\nCritiquing draft...")
    
    critique = critique_draft(draft)
    print("\n---CRITIQUE---")
    print(critique)
    
    print("\nRevision draft...")
    
    final_message = revise_draft(
        user_instruction,
        tone,
        draft,
        critique
    )
    print("\n---FINAL REVISED MESSAGE ---")
    print(final_message)
    
    print("CHECK:", __name__ == "__main__")
    
    if __name__ == "__main__":
        print("MAIN CONDITION WORKS")
        main()