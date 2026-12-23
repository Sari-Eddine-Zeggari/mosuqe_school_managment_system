from fastapi import FastAPI
import uvicorn as uv
from web import person as p,student as s


app = FastAPI()

app.include_router(p.router)
app.include_router(s.router)



if __name__ == '__main__':
    uv.run('main:app',host='localhost',reload=True)