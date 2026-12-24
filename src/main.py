from fastapi import FastAPI
import uvicorn as uv
from web import person as p,student as s,contact as c,admin as a,teacher as t, user as u,parent as pr

app = FastAPI()

app.include_router(p.router)
app.include_router(s.router)
app.include_router(c.router)
app.include_router(a.router)
app.include_router(t.router)
app.include_router(u.router)
app.include_router(pr.router)


if __name__ == '__main__':
    uv.run('main:app',host='localhost',reload=True)
