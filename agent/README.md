# Assessment agent

Receives a questionnaire definition plus uploaded files, asks Claude to answer only what the documents support, and returns suggested answers with confidence and evidence.

## Run locally

```bash
cd agent
npm install express cors multer express-rate-limit mammoth @anthropic-ai/sdk
ANTHROPIC_API_KEY=your-key node server.js
```

Serves on http://localhost:3000. Environment variables: `ANTHROPIC_API_KEY` (required), `ALLOWED_ORIGIN` (comma-separated front-end origins), `MODEL` (default claude-sonnet-5-5).
