import asyncio
import pandas as pd
import os
import streamlit as st
async def write_to_csv(feedback):
  """Writes feedback to a CSV file.

  Args:
    feedback: The feedback to write.
  """
  df = pd.DataFrame({'Feedback': [feedback]})
  df.to_csv('./feedback.csv', mode='a', index=False, header=not os.path.exists('./feedback.csv'))

df_csv=pd.read_csv('./feedback.csv')

def main():
    st.write("This is the main content")
    st.write(df_csv)
    st.title("User Feedback")
    # Feedback section
    with st.expander("Provide Feedback"):
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            if st.button("👍"):
                if 'feedback' not in st.session_state:
                    st.session_state.feedback = []
                st.session_state.feedback.append('Positive feedback')
                asyncio.run(write_to_csv("Positive Feedback"))
                st.write("Thank you for your positive feedback!")

        with col2:
            if st.button("👎"):
                if 'feedback' not in st.session_state:
                    st.session_state.feedback = []
                st.session_state.feedback.append('Negative feedback')
                asyncio.run(write_to_csv("Negative Feedback"))
                st.write("We appreciate your feedback. How can we improve?")

        # ... other button actions ...

    # Display collected feedback
    if 'feedback' in st.session_state:
        st.write("Collected Feedback:")
        for feedback in st.session_state.feedback:
            st.write(f"- {feedback}")

if __name__ == "__main__":
    main()