# Assumptions and decisions

1. **Visitor identity:** A normalized name (trimmed, case-insensitive, repeated spaces collapsed) is used to recognize returning visitors. This is a simple classroom assumption; names can collide or be entered differently. Production should use a verified phone/email plus a one-time code or a visitor-issued ID.
2. **Consent:** The visitor must actively check a consent box before upload. The prototype records that the upload was made through this consent flow but does not store a separate consent audit record. Production should record consent text/version, timestamp and withdrawal.
3. **Public display:** The shared `/display` page shows the latest 100 photos from all visitors. This is suitable only for a supervised demo with informed participants. A real venue should moderate photos and restrict who can display them.
4. **Previous photos:** The visitor-specific completion page is designed around a visitor ID. The simple demo upload route sends the visitor to a general confirmation page; the shared TV display shows the new and previously submitted photos. A production visitor portal should securely retrieve the visitor's own history.
5. **Duration:** Each slide is shown for seven seconds.
6. **File formats:** JPG, JPEG, PNG and WEBP are accepted based on file extension. Each file is limited to 5 MB; total request size is limited to 25 MB.
7. **Concurrent uploads:** SQLite handles the small classroom workload. Random filenames avoid collisions. Production should use a managed database and object storage with upload queues.
8. **Storage:** Images are stored in a local `uploads/` folder and records in `visitors.db`. Files persist until manually deleted.
9. **No accounts:** Visitors do not create passwords or accounts.
10. **No public deployment:** The project is intended to run locally for a demonstration. No hosted URL is available.
