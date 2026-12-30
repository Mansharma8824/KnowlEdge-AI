import uuid

from sqlalchemy import (
    ForeignKey,
    String,
    UniqueConstraint,
    Integer,
    BigInteger,
    Text,
)

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base, UUIDMixin, TimestampMixin
from pgvector.sqlalchemy import Vector
from app.core.config import settings



class Document(Base, UUIDMixin, TimestampMixin):

    __tablename__ = "documents"

    organization_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("organizations.id"),
        nullable=False,
        index=True
    )

    department_id: Mapped[uuid.UUID | None] = mapped_column(
        ForeignKey("departments.id", ondelete="SET NULL"),
        nullable=True
    )

    uploaded_by: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    title: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    original_filename: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    mime_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    status: Mapped[str] = mapped_column(
        String(30),
        default="uploaded",
        nullable=False
    )

    organization: Mapped["Organization"] = relationship(
        back_populates="documents"
    )

    department: Mapped["Department | None"] = relationship(
        back_populates="documents"
    )

    uploader: Mapped["User"] = relationship(
        back_populates="uploaded_documents"
    )

    versions: Mapped[list["DocumentVersion"]] = relationship(
        back_populates="document",
        cascade="all, delete-orphan"
    )
    
    
    
class DocumentVersion(Base, UUIDMixin, TimestampMixin):

    __tablename__ = "document_versions"

    __table_args__ = (
        UniqueConstraint(
            "document_id",
            "version_number",
            name="uq_document_version"
        ),
    )

    document_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("documents.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    version_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    storage_key: Mapped[str] = mapped_column(
        String(500),
        nullable=False
    )

    checksum: Mapped[str | None] = mapped_column(
        String(128),
        nullable=True
    )

    file_size: Mapped[int] = mapped_column(
        BigInteger,
        nullable=False
    )

    document: Mapped["Document"] = relationship(
        back_populates="versions"
    )

    chunks: Mapped[list["DocumentChunk"]] = relationship(
        back_populates="version",
        cascade="all, delete-orphan"
    )
    


import uuid

from sqlalchemy import (
    BigInteger,
    ForeignKey,
    Integer,
    Text,
    Identity
)


class DocumentChunk(Base, UUIDMixin, TimestampMixin):

    __tablename__ = "document_chunks"

    # Reference to the document version
    version_id: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("document_versions.id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    # Position of the chunk inside the document
    chunk_index: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    # Unique integer ID used to identify the vector in FAISS
    faiss_id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(),
        unique=True,
        nullable=False,
        index=True
    )

    # Original text of the chunk
    chunk_text: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    # Relationship with DocumentVersion
    version: Mapped["DocumentVersion"] = relationship(
        back_populates="chunks"
    )