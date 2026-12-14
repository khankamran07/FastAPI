# import FastAPI class from fastapi
from fastapi import FastAPI

# let build a api 
# for this first u make an object. you call app who is object of fastapi 
app = FastAPI()

# now you will define endpoint here
@app.get("/")

# Now you will create a method named `hello()` for this endpoint.
def hello():    
    return {'message':'hello My name is Kamran Khan'}

# lets create 1 more get request route called about 
@app.get('/about')

def about():
    return {'message':'i am learning FastAPI'}

