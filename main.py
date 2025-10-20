import uvicorn
from fastapi import FastAPI
from routers.battery import router_b
from routers.devices import router_d
from db.initial_data import data_db

app = FastAPI()
app.include_router(router_b)
app.include_router(router_d)


@app.on_event("startup")
def start_event():
    data_db()


if __name__ == "__main__":

    uvicorn.run("main:app", host="localhost", port=8000, reload=True)
