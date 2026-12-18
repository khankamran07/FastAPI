from fastapi import FastAPI
from pydantic import BaseModel



class User(BaseModel):
    id: int
    name: str
    gender : str


# now we can proceed with application
app = FastAPI()


@app.get('/user',response_model=User)
def get_user():
    # we r returning pydantic model
    return User(id = 1, name = 'kamran', gender = 'male') 