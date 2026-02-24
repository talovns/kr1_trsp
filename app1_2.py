from fastapi  import FastAPI
from fastapi.responses import FileResponse
app12 = FastAPI()

@app12.get('/')
async def root():
    return FileResponse("index.html", media_type="text/html")

