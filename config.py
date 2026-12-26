from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Config:
    bot_token: str = os.getenv("BOT_TOKEN") or "8956182345:AAHtuyL1W5duZndRmY3DySaon0e6-DYWkDI"
    admin_ids: tuple[int, ...] = (7662417593,)
    mongo_uri: str = (
        os.getenv("MONGO_URI")
        or "mongodb+srv://olloberganovbehruz650_db_user:4Grlp7lBV5AXhOYG@cluster0.invlrsq.mongodb.net/?retryWrites=true&w=majority"
    )
    db_name: str = os.getenv("DB_NAME") or "murojaat_bot"


config = Config()