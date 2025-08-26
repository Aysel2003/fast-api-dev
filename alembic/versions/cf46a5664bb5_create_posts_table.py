"""create posts table

Revision ID: cf46a5664bb5
Revises: 
Create Date: 2025-08-26 12:47:27.319592

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'cf46a5664bb5'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None: ## this is for making updates
    """Upgrade schema."""
    op.create_table('posts', sa.Column('id', sa.Integer(), nullable = False, primary_key = True),
                    sa.Column('title', sa.String(), nullable = False))
    pass


def downgrade() -> None: ## this is for deleting posts or columns
    """Downgrade schema."""
    op.drop_table('posts')
    pass
