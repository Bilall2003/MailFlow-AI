import joblib
import pandas as pd

# dataset=load_dataset("SetFit/enron_spam")

# df=dataset["test"]

# df_check=pd.DataFrame(df)

# test_col=df_check["text"]

# test_col.to_csv("test.csv",index=False)

saved_model=joblib.load("multi_nomial_1.joblib")
tests = [
    "We noticed a new sign-in to your Google Account.",
    "If this was you, you don't need to do anything.",
    "If not, we'll help you secure your account.",
    """We noticed a new sign-in to your Google Account
    on a Windows device. If this was you, you don't need
    to do anything. If not, we'll help you secure your account.""",
    "meet at 2pm",
    "report to sir ASAP",
    """Dear Customer,
 
I hope you’re having a good day.
 
We sincerely apologize for the inconvenience caused and appreciate your patience. Please be assured that we are committed to repairing your product properly and efficiently.
 
Our repair process may take up to 10 working days, which includes:
 
·        Initial assessment by our product engineers
 
·        Completion of necessary repairs
 
·        Delivery of the repaired product back to you
 
We are doing our best to expedite this without compromising quality and appreciate your continued patience.
""",
    """
We noticed unusual activity on your account. As a security measure, your access has been temporarily restricted. To restore your account, you must click the link below and verify your login credentials within 24 hours or your account will be permanently closed.
Verify Your Account Now
Sincerely,
Customer Support Team
    """,

    """

Ahead of our sync tomorrow at 10:00 AM, I wanted to share the updated project timeline. I have attached the latest PDF deck with the Q4 projections for everyone to review.
Please take a look at the revised milestone dates on slide 4. We will spend the first 15 minutes of the meeting discussing if we need to adjust the launch date based on these new numbers.
See you all tomorrow in the main conference room (and on Zoom).

"""
]

for email in tests:
    probabilities = saved_model.predict_proba([email])[0]
    prediction = saved_model.predict([email])[0]

    print("\nEmail:", email)
    print("Prediction:", prediction)
    print(dict(zip(saved_model.classes_, probabilities.round(3))))