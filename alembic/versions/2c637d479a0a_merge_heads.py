"""merge heads

Revision ID: 2c637d479a0a
Revises: 056e6e862f6c, 2b769d1f1151
Create Date: 2025-08-26 16:27:25.415637

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2c637d479a0a'
down_revision: Union[str, Sequence[str], None] = ('056e6e862f6c', '2b769d1f1151')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
