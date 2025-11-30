"""create_purchases

Revision ID: 087a0518480a
Revises: 4934a345823e
Create Date: 2025-11-17 19:22:36.496504

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa



revision: str = '087a0518480a'
down_revision: Union[str, Sequence[str], None] = '4934a345823e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    
    op.create_table('purchases',
    sa.Column('customer_id', sa.Integer(), nullable=False),
    sa.Column('promo_code_id', sa.Integer(), nullable=True),
    sa.Column('purchase_date', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('purchase_total', sa.Float(), nullable=False),
    sa.Column('products', sa.JSON(), nullable=False),
    sa.Column('payment_method', sa.String(length=30), nullable=False),
    sa.Column('id', sa.Integer(), autoincrement=True, nullable=False),
    sa.Column('created_at', sa.TIMESTAMP(), server_default=sa.text('now()'), nullable=False),
    sa.Column('updated_at', sa.TIMESTAMP(), server_default=sa.text('now()'), nullable=True),
    sa.PrimaryKeyConstraint('id')
    )
    


def downgrade() -> None:
    """Downgrade schema."""
    
    op.drop_table('purchases')
    
