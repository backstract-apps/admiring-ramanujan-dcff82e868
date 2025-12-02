from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    username = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    subscription_plan = Column(String, primary_key=False )
    storage_limit_mb = Column(Integer, primary_key=False )
    last_login = Column(DateTime, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Folders(Base):
    __tablename__ = 'folders'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    parent_folder_id = Column(Integer, primary_key=False )
    order_index = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Notes(Base):
    __tablename__ = 'notes'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    folder_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    content_markdown = Column(String, primary_key=False )
    is_archived = Column(Integer, primary_key=False )
    is_trashed = Column(Integer, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Tags(Base):
    __tablename__ = 'tags'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    name = Column(String, primary_key=False )
    color_hex = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class NoteVersions(Base):
    __tablename__ = 'note_versions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    note_id = Column(Integer, primary_key=False )
    content_snapshot = Column(String, primary_key=False )
    version_timestamp = Column(DateTime, primary_key=False )


class SharedAccess(Base):
    __tablename__ = 'shared_access'
    id = Column(Integer, primary_key=True, autoincrement=True )
    note_id = Column(Integer, primary_key=False )
    shared_with_user_id = Column(Integer, primary_key=False )
    permission_level = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class NoteTagsJoin(Base):
    __tablename__ = 'note_tags_join'
    note_id = Column(Integer, primary_key=True )
    tag_id = Column(Integer, primary_key=True )


