"""add created_at and updated_at to ingredients

Revision ID: c3a1d2e4f5a6
Revises: afabec07e4a6
Create Date: 2025-11-06 00:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c3a1d2e4f5a6'
down_revision: Union[str, Sequence[str], None] = 'afabec07e4a6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Add audit timestamps to ingredients."""
    with op.batch_alter_table('ingredients') as batch:
        batch.add_column(sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False))
        batch.add_column(sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False))


def downgrade() -> None:
    """Remove audit timestamps from ingredients."""
    with op.batch_alter_table('ingredients') as batch:
        batch.drop_column('updated_at')
        batch.drop_column('created_at')
