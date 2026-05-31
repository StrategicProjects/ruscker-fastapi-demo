"""Minimal FastAPI demo for the Ruscker showcase.

FastAPI serves at the root `/`. Ruscker mounts the app under a subpath
(e.g. `/box/api/fastapi/`) and **strips that prefix before forwarding**,
so no `root_path` is needed — `SCRIPT_NAME` defaults to "" (root). The
`/app` rewriter + runtime shim prefix the browser-side URLs back to the
mount, and Ruscker also rewrites any internal-authority URL the app might
emit. No SHINYPROXY_PUBLIC_PATH involved.
"""

import os

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

# Honour SCRIPT_NAME if an operator sets it; under Ruscker's stripping
# proxy the default "" (serve at root) is correct.
root_path = os.getenv("SCRIPT_NAME", "")

app = FastAPI(title="Ruscker FastAPI demo", version="0.1.0", root_path=root_path)

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_class=HTMLResponse, tags=["home"])
async def home(request: Request):
    return templates.TemplateResponse(name="home.html", request=request)


@app.get("/about", response_class=HTMLResponse, tags=["about"])
async def about(request: Request):
    return templates.TemplateResponse(name="about.html", request=request)
