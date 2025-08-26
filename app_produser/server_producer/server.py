from fastapi import FastAPI
from fastapi import HTTPException
from manager import Manager
import uvicorn


app = FastAPI()

manager = Manager()
print("is connected")

@app.get("/")
def get_data():
    try:

        interest ,not_interest = manager.manage_data_to_the_server()
        return {"interest":interest,"not_interest":not_interest }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == '__main__':
    uvicorn.run(app, host="0.0.0.0", port=8004)
