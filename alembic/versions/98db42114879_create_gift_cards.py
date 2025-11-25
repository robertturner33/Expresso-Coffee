"""create_gift_cards

Revision ID: 98db42114879
Revises: 087a0518480a
Create Date: 2025-11-17 19:23:02.377808

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa



revision: str = '98db42114879'
down_revision: Union[str, Sequence[str], None] = '087a0518480a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
   
    op.create_table('giftcards',
    sa.Column('code', sa.String(), nullable=False),
    sa.Column('purchase_date', sa.Date(), nullable=False),
    sa.Column('initial_balance', sa.Float(), nullable=False),
    sa.Column('remaining_balance', sa.Float(), nullable=False),
    sa.Column('active', sa.Boolean(), nullable=False),
    sa.Column('id', sa.Integer(), autoincrement=True, nullable=False),
    sa.Column('created_at', sa.TIMESTAMP(), server_default=sa.text('now()'), nullable=False),
    sa.Column('updated_at', sa.TIMESTAMP(), server_default=sa.text('now()'), nullable=True),
    sa.PrimaryKeyConstraint('id')
    )
    


def downgrade() -> None:
    """Downgrade schema."""
   
    op.drop_table('giftcards')
    
