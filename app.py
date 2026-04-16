import streamlit as st

st.title("Cold Email Personalization Generator")

Name = st.text_input("Recipient Name")
Company = st.text_input("Company Name")
Role = st.text_input("Role")
skills = st.text_input("Your Skills")

email_input = st.text_input("Recipient Email")

if email_input:
    if "@" in email_input and "." in email_input:
        st.success("Valid Email Format")
    else:
        st.error("Invalid Email")


if st.button("Generate Email"):
    email = f"""
Hi {Name},

I came across your profile while researching {Company}, and I was really impressed by your work.

I am interested in the {Role} role and have skills in {skills}. I believe my background aligns well with your team.

I would love to connect and learn from your experience.

Thank you for your time.

Best regards,  
Sonali
"""
    st.text_area("Generated Email", email)