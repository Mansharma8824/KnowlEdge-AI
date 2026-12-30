# Register all models
from app.models.organization import Organization
from app.models.department import Department
from app.models.user import User

from app.models.document import (
    Document,
    DocumentVersion,
    DocumentChunk
)

from app.models.permission import DocumentPermission

from app.models.conversation import (
    Conversation,
    Message
)


__all__ = [
    "Organization",
    "Department",
    "User",
    "Document",
    "DocumentVersion",
    "DocumentChunk",
    "DocumentPermission",
    "Conversation",
    "Message"
]