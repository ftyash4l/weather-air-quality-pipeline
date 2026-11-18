import os
from dotenv import load_dotenv

print("Looking for .env in:", os.getcwd())
print("File found:", load_dotenv())

print("DB_HOST =", os.getenv("DB_HOST"))
print("DB_USER =", os.getenv("DB_USER"))
print("DB_NAME =", os.getenv("DB_NAME"))
pw = os.getenv("DB_PASSWORD")
print("Password length =", len(pw) if pw else "NOT FOUND")