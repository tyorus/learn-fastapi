from fastapi import FastAPI # import fastapi

app = FastAPI() # create fastapi instance

@app.get("/") # create a path/endpoint/route operation and its decorator
async def root(): # path operation function
    return {"message": "Hello World"} # return the content