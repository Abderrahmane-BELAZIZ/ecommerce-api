# database.py
import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

# Loads the .env file when running locally.
# On the cloud server, MONGODB_URL is set directly as an environment variable.
load_dotenv()

MONGODB_URL = os.getenv("MONGODB_URL")

if not MONGODB_URL:
    raise ValueError(
        "The MONGODB_URL environment variable is not set. "
        "Create a .env file locally or set the variable on your server."
    )

# Creates a client connection shared across the whole app.
# Motor is async — it doesn't block while waiting for MongoDB to respond.
client = AsyncIOMotorClient(MONGODB_URL)

# Select the database and collection.
# These names must match what you created in Atlas.
db = client["ecommerce"]
products_collection = db["products"]
