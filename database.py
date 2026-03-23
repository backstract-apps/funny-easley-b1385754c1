

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-ffe8ddb4d76b4fbab9c60056894e9114-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQyNTg4NzcsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQxYTExLWQ3MDEtN2JhNy05MzQzLTFlMzNhOGFhZmQyYiJdfSwicnciOnsibnMiOlsiMDE5ZDFhMTEtZDcwMS03YmE3LTkzNDMtMWUzM2E4YWFmZDJiIl19fSwicmlkIjoiMmM2Zjc1NzYtY2NmMi00NzI4LTlhMmYtNGRmYzk1OGUxMjMwIn0.wSvsHpDzh2i717Dib7YuyFAFPPJoixsYzV7kl-YreKIwe-THm3UyJ-fGVbQsDLjlcv5M0tfrcrBFvB_SFIRNCQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

