import configparser
import pathlib

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

config_path = pathlib.Path(__file__).parent.parent.joinpath("config.ini")

config = configparser.ConfigParser()
config.read(config_path)

username = config.get("DB", "user")
password = config.get("DB", "password")
db_name = config.get("DB", "db_name")
domain = config.get("DB", "domain")
port = config.get("DB", "port")

DATABASE_URL = f"postgresql://{username}:{password}@{domain}:{port}/{db_name}"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
