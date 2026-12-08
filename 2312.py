from fastapi import FastAPI, Depends

app = FastAPI()

def get_name():
    return "Alex"
@app.get("/")
def hello(name = Depends(get_name)):
    return {"name": name}
