# MemoryOS — Full Professional Website

This package recreates the supplied reference composition for your AI Memory Reconstruction project.

## Included frontend assets

frontend/
  index.html
  style.css
  app.js
  assets/
    memory-logo.svg
    memory-landscape.svg
    whatsapp.svg
    instagram.svg
    youtube.svg
    file.svg

No external stock photos are required for the design. The landscape/background is included locally as `memory-landscape.svg`, and the platform graphics are local SVG files.

## Backend integration

`main.py` serves the frontend correctly:
- `/` → website
- `/static/...` → CSS, JS and image assets
- `/docs` → FastAPI Swagger
- `/memory/ask` → your existing `ai_generate.ask_memory`
- `/health` → health check
- `/memory/import` → safe upload integration point

## IMPORTANT

For your existing project, keep your working:
- ai_generate.py
- ai_memory.py
- semantic_search.py
- memory_search.py
- data_import.py
- mydatabase.db
- sample_memory_data.json
- evaluation files

Replace your old frontend folder with this `frontend` folder.

If you replace `main.py`, make sure your existing `ai_generate.py` contains `ask_memory`.

## Run

PowerShell:

$env:GROQ_API_KEY="YOUR_KEY"
uvicorn main:app --reload

Open:
http://127.0.0.1:8000/

Swagger:
http://127.0.0.1:8000/docs

## Presentation flow

1. Home — explain the problem and concept.
2. Import — choose a source and show file upload.
3. Memory — ask "What did I learn about searching algorithms?"
4. Timeline — show chronological records.
5. Process — explain Import → Structure → Retrieve → Reconstruct.

The website is designed for a projector: larger headings, stronger contrast and clear section spacing.


Visual note: this version preserves the previous design and changes only the white text used on the outer photographic side areas to black for readability.
