import joblib
import numpy as np


mlb_loader=joblib.load("label_binarizer.joblib")
model_1=joblib.load("category_classifier_logreg_randomsearch_1s.joblib")
model_2=joblib.load("category_classifier_random_forest_randomsearch_1.joblib")
model_3=joblib.load("category_classifier_random_forest_randomsearch_2.joblib")
model_4=joblib.load("category_classifier_random_forest_randomsearch_3.joblib")
model_5=joblib.load("category_classifier_SVC_randomsearch_1.joblib")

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

""",

"Problems happen. Solutions are better. For a limited time, get [Discount/Offer, e.g., 25% off your next order] using code [PROMOCODE] at checkout.",

"Could you please check available options, flight schedules, and any current promotional fares or discounts? Once you share the itinerary and cost breakdown, I will review and confirm the booking."
]

for email in tests:

    probabilities = model_5.predict_proba([email])[0]

    print("\nProbabilities:", probabilities)

    threshold = 0.3

    predictions = (probabilities >= threshold).astype(int)   #return[0,0,1,0,0...till total label]

    # If no label is selected, select the highest probability
    if predictions.sum() == 0: #[sum upper 0,1 list if all 0 then argmax method apply else threshold apply]
        predictions[np.argmax(probabilities)] = 1

    predicted_labels = mlb_loader.inverse_transform(
        predictions.reshape(1, -1)
    )


    print("Predicted categories:", predicted_labels[0])

print(mlb_loader.classes_)


    