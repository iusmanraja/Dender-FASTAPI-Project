from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return{
        "Messege": "Hello From FastAPI"
    }