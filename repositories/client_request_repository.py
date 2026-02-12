from sqlalchemy.orm import Session
from ferreteria_backend.database.database import SessionLocal
from ferreteria_backend.database.models import ClientRequest

class ClientRequestRepository:

    @staticmethod
    def create(text, image_path=None, audio_path=None):
        db: Session = SessionLocal()
        try:
            req = ClientRequest(
                text_input=text,
                image_path=image_path,
                audio_path=audio_path
            )
            db.add(req)
            db.commit()
            db.refresh(req)
            return req
        finally:
            db.close()
