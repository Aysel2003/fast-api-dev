"""add foreign-key to posts table

Revision ID: 1650d458308f
Revises: dadf05711a2c
Create Date: 2025-08-26 15:28:56.175246

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1650d458308f'
down_revision: Union[str, Sequence[str], None] = 'dadf05711a2c'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column('posts', sa.Column('owner_id', sa.Integer(), nullable = False))
    op.create_foreign_key('post_users_fk', source_table = 'posts', referent_table = 'users',
                          local_cols = ['owner_id'], remote_cols = ['id'], ondelete = 'CASCADE')
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint('post_users_fk', table_name = 'posts')
    op.drop_column('posts', 'owner_id')
    pass
