import os
from google import genai

# The SDK auto-reads GOOGLE_APPLICATION_CREDENTIALS and GOOGLE_CLOUD_PROJECT
project = os.environ["GOOGLE_CLOUD_PROJECT"]
location = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")

print(f"Project: {project}")
print(f"Location: {location}")
print(f"Key file set: {bool(os.environ.get('GOOGLE_APPLICATION_CREDENTIALS'))}")

client = genai.Client(vertexai=True, project=project, location=location)

# List available models - this proves auth + API enablement both work
print("\nFetching available models (first 5)...")
for m in client.models.list(config={"page_size": 5}):
    print(f"  - {m.name}")
print("\nAuth verified.")
