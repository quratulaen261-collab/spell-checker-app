import streamlit as st
from spellchecker import SpellChecker

# Title and description
st.title("Spell Checker App")
st.write("Type a sentence below to check for spelling mistakes and see suggestions.")

# Input text box
sentence = st.text_area("Enter your sentence:")

# Button to trigger spell checking
if st.button("Check Spelling"):
    if sentence.strip():
        spell = SpellChecker()
        words = sentence.split()
        misspelled = spell.unknown(words)

        if not misspelled:
            st.success("No spelling mistakes found!")
        else:
            st.warning("Possible spelling mistakes detected:")
            for word in misspelled:
                correction = spell.correction(word)
                suggestions = spell.candidates(word)

                # Display each incorrect word with correction and suggestions
                st.markdown(f"**'{word}'** might be incorrect.")
                st.write(f"Did you mean: **{correction}**?")
                st.write(f"Suggestions: {', '.join(suggestions)}")
                st.write("---")
    else:
        st.error("Please enter a sentence to check.")


