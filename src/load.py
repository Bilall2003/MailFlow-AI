import pandas as pd
from datasets import load_dataset

def load_clean_data_spam():

    dataset=load_dataset("SetFit/enron_spam")

    df=(dataset['train'])

    df_final=pd.DataFrame(df)

    df_final.rename(columns={"label_text":"labels"},inplace=True)
    
    return df_final

def load_clean_data_category():

    dataset=load_dataset("imnim/multiclass-email-classification")
    df=dataset['train']

    df_final=pd.DataFrame(df)

    df_final.dropna(subset=["subject", "body"], inplace=True)

    df_final.drop_duplicates(
        subset=["subject", "body"],
        keep="first",
        inplace=True
    )

    df_final["text"] = (
        df_final["subject"] + " " + df_final["body"]
    )

    df_final.reset_index(drop=True, inplace=True)

    return df_final

def load_clean_data_priority():

    dataset=load_dataset("Davidglown123/student_email_priority_dataset_v2")

    df=dataset["train"]

    df_final=pd.DataFrame(df)

    df_final.dropna(subset=["subject", "body"], inplace=True)
    
    df_final.drop_duplicates(
        subset=["subject", "body"],
        keep="first",
        inplace=True
    )
    df_final.reset_index(drop=True,inplace=True)

    df_final["email_text"]= df_final["subject"] + " " + df_final["body"]

    # print(df_final[df_final["urgency"]=="High"].head(10))

    # print(df_final["urgency"].value_counts())

    return df_final

def load_clean_data_phishing():

    dataset=load_dataset("zefang-liu/phishing-email-dataset")

    df=dataset["train"]

    df_final=pd.DataFrame(df)

    df_final.drop(columns="Unnamed: 0", inplace=True)

    df_final.dropna(inplace=True)

    return df_final

if __name__=="__main__":
    
    # obj1=load_clean_data_spam()
    # obj2=load_clean_data_category()
    # obj3=load_clean_data_priority()
    obj4=load_clean_data_phishing()