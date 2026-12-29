from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base, UUIDMixin, TimestampMixin

class Organization(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "organizations"
    
    name : Mapped[str] = mapped_column(
        String(200),
        nullable= False
    )
    
    slug: Mapped[str] = mapped_column(
        String(100),
        unique= True,
        index= True,
        nullable= False
    )
    
    status : Mapped[str] = mapped_column(
        String(30),
        default= "active",
        nullable= False
    )
    
    departments : Mapped[list["Department"]] = relationship(
        back_populates= "organization")
    
    users: Mapped[list["User"]] = relationship(
        back_populates= "organization"
    )
    
    documents: Mapped[list["Document"]] = relationship(
        back_populates= "organization"
    )
    
    conversations: Mapped[list["Conversation"]] = relationship(
        back_populates="organization"
    )
    
    
