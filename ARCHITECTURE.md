# Architecture

## Stack choice
Flask is a lightweight Python web framework that is easy to run and explain in a classroom demonstration. SQLite avoids requiring a separate database server. Vanilla JavaScript periodically refreshes the shared display without a frontend build process.

## Components
- **Visitor form (`/`)** collects name, photos and explicit consent.
- **Upload handler (`POST /upload`)** validates inputs, identifies a visitor, saves files and inserts photo records.
- **SQLite** stores visitor and photo metadata.
- **Uploads folder** stores image bytes under random names.
- **Slideshow API (`/api/slides`)** returns image URLs and visitor names as JSON.
- **TV display (`/display`)** polls the API and rotates images every seven seconds.

## Data model
`visitors(id, name, name_key, created_at)`  
`photos(id, visitor_id, filename, uploaded_at)`  
One visitor has many photos. `photos.visitor_id` references `visitors.id`.

## Flow diagram
```text
Visitor browser
    |
    | name + photos + consent
    v
Flask upload route ---- validates type/size
    |                         |
    | normalized name         v
    +--------------------> Local uploads/
    |
    v
SQLite: visitors + photos
    |
    v
GET /api/slides <----- TV browser (/display)
    |                       |
    +---- JSON image URLs --+
                            |
                            v
                    7-second slideshow
```

## Identity and privacy
Identity uses normalized names only and is not secure identity proof. Consent is required in the form, but this prototype does not provide consent withdrawal or deletion controls. Do not use real sensitive/private photos in a public demo. Production needs authenticated admin controls, moderation, HTTPS, a documented retention period, deletion workflow, verified visitor identity and private storage.

## Validation and simultaneous uploads
The server allowlists four extensions, rejects files above 5 MB, applies a 25 MB request cap, and generates unique filenames. Flask processes each request independently; SQLite is sufficient for a small demo but may serialize writes under load. For production, use a background queue, object storage and a managed database.
