"""add content column to posts table

Revision ID: 403f731af201
Revises: cf46a5664bb5
Create Date: 2025-08-26 13:13:27.215045

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '403f731af201'
down_revision: Union[str, Sequence[str], None] = 'cf46a5664bb5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('content', sa.String(), nullable = False))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'content')
    pass
