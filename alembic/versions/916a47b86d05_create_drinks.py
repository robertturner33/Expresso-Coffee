"""create_drinks

Revision ID: 916a47b86d05
Revises: 
Create Date: 2025-11-17 19:20:32.102080

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa



revision: str = '916a47b86d05'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    
    op.create_table('drinks',
    sa.Column('active', sa.Boolean(), nullable=False),
    sa.Column('name', sa.String(), nullable=False),
    sa.Column('description', sa.String(), nullable=True),
    sa.Column('ingredients', sa.String(), nullable=True),
    sa.Column('type', sa.String(), nullable=False),
    sa.Column('production_cost', sa.Numeric(precision=12, scale=2), nullable=False),
    sa.Column('mark_up_percentage', sa.Numeric(precision=5, scale=2), nullable=False),
    sa.Column('sale_price', sa.Numeric(precision=12, scale=2), sa.Computed('(production_cost * (1 + (mark_up_percentage / 100.0)))', persisted=True), nullable=False),
    sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('updated_at', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('id', sa.Integer(), autoincrement=True, nullable=False),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('name')
    )
    


def downgrade() -> None:
    """Downgrade schema."""
    
    op.drop_table('drinks')
    
