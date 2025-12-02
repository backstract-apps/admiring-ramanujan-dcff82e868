from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    username: Optional[str]=None
    password_hash: Optional[str]=None
    subscription_plan: Optional[str]=None
    storage_limit_mb: Optional[int]=None
    last_login: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    username: Optional[str]=None
    password_hash: Optional[str]=None
    subscription_plan: Optional[str]=None
    storage_limit_mb: Optional[int]=None
    last_login: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Folders(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    parent_folder_id: Optional[int]=None
    order_index: Optional[int]=None
    created_at: Optional[Any]=None


class ReadFolders(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    parent_folder_id: Optional[int]=None
    order_index: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Notes(BaseModel):
    user_id: Optional[int]=None
    folder_id: Optional[int]=None
    title: Optional[str]=None
    content_markdown: Optional[str]=None
    is_archived: Optional[int]=None
    is_trashed: Optional[int]=None
    updated_at: Optional[Any]=None


class ReadNotes(BaseModel):
    user_id: Optional[int]=None
    folder_id: Optional[int]=None
    title: Optional[str]=None
    content_markdown: Optional[str]=None
    is_archived: Optional[int]=None
    is_trashed: Optional[int]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tags(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTags(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class NoteVersions(BaseModel):
    note_id: Optional[int]=None
    content_snapshot: Optional[str]=None
    version_timestamp: Optional[Any]=None


class ReadNoteVersions(BaseModel):
    note_id: Optional[int]=None
    content_snapshot: Optional[str]=None
    version_timestamp: Optional[Any]=None
    class Config:
        from_attributes = True


class SharedAccess(BaseModel):
    note_id: Optional[int]=None
    shared_with_user_id: Optional[int]=None
    permission_level: Optional[str]=None
    created_at: Optional[Any]=None


class ReadSharedAccess(BaseModel):
    note_id: Optional[int]=None
    shared_with_user_id: Optional[int]=None
    permission_level: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class NoteTagsJoin(BaseModel):
    note_id: int
    tag_id: int


class ReadNoteTagsJoin(BaseModel):
    note_id: int
    tag_id: int
    class Config:
        from_attributes = True




class PostNoteTagsJoin(BaseModel):
    note_id: int = Field(...)
    tag_id: int = Field(...)

    class Config:
        from_attributes = True



class PostTags(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    username: Optional[str]=None
    password_hash: Optional[str]=None
    subscription_plan: Optional[str]=None
    storage_limit_mb: Optional[int]=None
    last_login: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotes(BaseModel):
    user_id: Optional[int]=None
    folder_id: Optional[int]=None
    title: Optional[str]=None
    content_markdown: Optional[str]=None
    is_archived: Optional[int]=None
    is_trashed: Optional[int]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    folder_id: Optional[int]=None
    title: Optional[str]=None
    content_markdown: Optional[str]=None
    is_archived: Optional[int]=None
    is_trashed: Optional[int]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutNoteVersionsId(BaseModel):
    id: int = Field(...)
    note_id: Optional[int]=None
    content_snapshot: Optional[str]=None
    version_timestamp: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    username: Optional[str]=None
    password_hash: Optional[str]=None
    subscription_plan: Optional[str]=None
    storage_limit_mb: Optional[int]=None
    last_login: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostSharedAccess(BaseModel):
    note_id: Optional[int]=None
    shared_with_user_id: Optional[int]=None
    permission_level: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutSharedAccessId(BaseModel):
    id: int = Field(...)
    note_id: Optional[int]=None
    shared_with_user_id: Optional[int]=None
    permission_level: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutFoldersId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    parent_folder_id: Optional[int]=None
    order_index: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutNoteTagsJoinNoteId(BaseModel):
    note_id: int = Field(...)
    tag_id: int = Field(...)

    class Config:
        from_attributes = True



class PutTagsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    name: Optional[str]=None
    color_hex: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostNoteVersions(BaseModel):
    note_id: Optional[int]=None
    content_snapshot: Optional[str]=None
    version_timestamp: Optional[str]=None

    class Config:
        from_attributes = True



class PostFolders(BaseModel):
    user_id: Optional[int]=None
    name: Optional[str]=None
    parent_folder_id: Optional[int]=None
    order_index: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetNoteVersionsIdQueryParams(BaseModel):
    """Query parameter validation for get_note_versions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNoteTagsJoinNoteIdQueryParams(BaseModel):
    """Query parameter validation for delete_note_tags_join_note_id"""
    note_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetNotesIdQueryParams(BaseModel):
    """Query parameter validation for get_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSharedAccessIdQueryParams(BaseModel):
    """Query parameter validation for delete_shared_access_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFoldersIdQueryParams(BaseModel):
    """Query parameter validation for get_folders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoldersIdQueryParams(BaseModel):
    """Query parameter validation for delete_folders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNoteTagsJoinNoteIdQueryParams(BaseModel):
    """Query parameter validation for get_note_tags_join_note_id"""
    note_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSharedAccessIdQueryParams(BaseModel):
    """Query parameter validation for get_shared_access_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNoteVersionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_note_versions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
