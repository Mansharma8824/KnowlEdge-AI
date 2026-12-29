import uuid
from sqlalchemy import ForeignKey, String, UniqueConstraint

from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base, UUIDMixin, TimestampMixin

class Department(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "departments"
    
    __table_args__ = (
        UniqueConstraint(
            "organization_id",
            "name",
            name= "uq_department_org_name"
        )
    )
    
    organization_id : Mapped[uuid.UUID] = mapped_column(
        ForeignKey("organizations.id", ondelete= "CASCADE"),
        nullable= False,
        index= True
    )
    
    name: Mapped[str] = mapped_column(
        String(100),
        nullable= False
    )
    
    organization: Mapped["Organization"] = relationship(
        back_populates="departments"
    )

    users: Mapped[list["User"]] = relationship(
        back_populates="department"
    )

    documents: Mapped[list["Document"]] = relationship(
        back_populates="department"
    )
    
    