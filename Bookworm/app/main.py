from fastapi import FastAPI
import routers.books as books_router

app = FastAPI()
app.include_router(books_router.router)


@app.get("/health")
def check_health():
    return {"status": "ok"}
