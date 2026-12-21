from fastapi import FastAPI
import uvicorn as uv
import web.person as p

app = FastAPI()

app.include_router(p.router)



if __name__ == '__main__':
    uv.run('main:app',host='localhost',reload=True)