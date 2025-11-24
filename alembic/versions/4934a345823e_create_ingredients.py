"""create_ingredients

Revision ID: 4934a345823e
Revises: 70812602a334
Create Date: 2025-11-17 19:22:02.077464

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


.
revision: str = '4934a345823e'
down_revision: Union[str, Sequence[str], None] = '70812602a334'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    
    op.create_table('ingredients',
    sa.Column('name', sa.String(length=100), nullable=False),
    sa.Column('active', sa.Boolean(), nullable=False),
    sa.Column('purchasing_cost', sa.Float(), nullable=False),
    sa.Column('unit_amount', sa.Float(), nullable=False),
    sa.Column('unit_of_measure', sa.String(), nullable=False),
    sa.Column('allergens', sa.String(), nullable=True),
    sa.Column('id', sa.Integer(), autoincrement=True, nullable=False),
    sa.Column('created_at', sa.TIMESTAMP(), server_default=sa.text('now()'), nullable=False),
    sa.Column('updated_at', sa.TIMESTAMP(), server_default=sa.text('now()'), nullable=True),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('name')
    )
    


def downgrade() -> None:
    """Downgrade schema."""
    
    op.drop_table('ingredients')
    
