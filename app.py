import streamlit as st

st.title("AI Smart Code Reviewer")

st.write("Paste a code snippet and receive AI feedback before human review.")

code = st.text_area("Enter code here")

if st.button("Review Code"):

    prompt = f"""
    You are a senior software engineer performing a code review.

    Review the following code snippet and provide:

    1. Three improvements related to readability, structure, or maintainability.
    2. One positive note.
    3. One refactoring suggestion (include improved code if possible).

    Code:
    {code}
    """

    st.subheader("AI Review")

    # Simulated output (for prototype)
    st.write("""
    **Positive Note**
    - The function is short and easy to follow.

    **Suggested Improvements**
    1. Use descriptive variable names.
    2. Add input validation to avoid runtime errors.
    3. Follow consistent formatting and spacing.

    **Refactoring Example**
    ```python
    def calculate_ratio(value1, value2, divisor):
        if divisor == 0:
            raise ValueError("Divisor cannot be zero")
        return (value1 + value2) / divisor
    ```
    """)
