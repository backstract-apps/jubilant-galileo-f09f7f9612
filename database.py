

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-5ca545041e524e558cdbe0037ede9cda-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY3MzgwNjYsInAiOnsicm9hIjp7Im5zIjpbIjJkZGRhODJlLTg5ZGMtNDc0YS1iNWFlLWUyYmQ0YzMxMTk5MyJdfSwicnciOnsibnMiOlsiMmRkZGE4MmUtODlkYy00NzRhLWI1YWUtZTJiZDRjMzExOTkzIl19fSwicmlkIjoiOGMyMTA5YjktODg2NC00Yjk4LWIwZjMtOTllNTQzYThlNWI3In0.IUFwrKdH2KeqUH2H5n3g0fuMDkzHgtQNsza0N3Nmtf3occXhGjfm9XltMHbR6lxo_TEBGQevqm0UkeKaovlCBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

