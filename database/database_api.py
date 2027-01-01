from fastapi import FastAPI
import uvicorn
from database.schema import emailcheck
from database.database_file import check_email_exists

app= FastAPI(
    title="email_intelligence db",
    version="1.0.0"
)

@app.get("/")

def home(message="email_intelligence database api is running........"):

    return{
        "message":message,
        "status":"successfull"
    }

@app.post("/check-email")
def check_email(data: emailcheck):

    email_id = data.email_id

    email_exist=check_email_exists(email_id)

    return {
        "email_id": email_id,
        "email_exist":email_exist,
        "message": "Email ID received successfully"
    }

if __name__=="__main__":

    uvicorn.run(
        "database.database_api:app",  # foldername.filename:flaskapp
        host="0.0.0.0",
        port=5008,
        reload=True
    )

