"""add last few columns to posts table

Revision ID: 2b769d1f1151
Revises: 1650d458308f
Create Date: 2025-08-26 15:59:23.854991

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

############# THIS IS THE MAIN ONE
# revision identifiers, used by Alembic.
revision: str = '2b769d1f1151'
down_revision: Union[str, Sequence[str], None] = '1650d458308f'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column(
        'published', sa.Boolean(), nullable = False, server_default = 'TRUE'))
    op.add_column('posts', sa.Column(
        'created_at', sa.TIMESTAMP(timezone = True), nullable = False, server_default = sa.text('NOW()')))
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column('posts', 'published')
    op.drop_column('posts', 'created_at')
    pass