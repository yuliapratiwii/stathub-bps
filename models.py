from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class News(db.Model):
    __tablename__ = "news"

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(300), nullable=False)

    url = db.Column(db.String(500), unique=True, nullable=False)
    
    publish_date = db.Column(db.String(100))

    # Waktu data masuk ke database
    scraped_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )

    def __repr__(self):
        return f"<News {self.title}>"

class SyncLog(db.Model):
    __tablename__ = "sync_log"

    id = db.Column(db.Integer, primary_key=True)

    sync_time = db.Column(
        db.DateTime,
        default=datetime.now,
        nullable=False
    )

    new_news = db.Column(
        db.Integer,
        nullable=False
    )

    def __repr__(self):
        return f"<SyncLog {self.sync_time}>"