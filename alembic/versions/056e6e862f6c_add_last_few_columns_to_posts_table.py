"""add last few columns to posts table

Revision ID: 056e6e862f6c
Revises: 1650d458308f
Create Date: 2025-08-26 15:49:23.302157

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '056e6e862f6c'
down_revision: Union[str, Sequence[str], None] = '1650d458308f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
