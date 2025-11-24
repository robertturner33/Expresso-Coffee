"""create_customer

Revision ID: ff4f7710a70e
Revises: 916a47b86d05
Create Date: 2025-11-17 19:21:01.662701

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa



revision: str = 'ff4f7710a70e'
down_revision: Union[str, Sequence[str], None] = '916a47b86d05'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    
    op.create_table('customers',
    sa.Column('active', sa.Boolean(), nullable=False),
    sa.Column('first_name', sa.String(length=50), nullable=False),
    sa.Column('last_name', sa.String(length=50), nullable=False),
    sa.Column('email', sa.String(), nullable=False),
    sa.Column('phone_number', sa.String(length=10), nullable=False),
    sa.Column('lifetime_spent', sa.Numeric(precision=10, scale=2), nullable=False),
    sa.Column('id', sa.Integer(), autoincrement=True, nullable=False),
    sa.Column('created_at', sa.TIMESTAMP(), server_default=sa.text('now()'), nullable=False),
    sa.Column('updated_at', sa.TIMESTAMP(), server_default=sa.text('now()'), nullable=True),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_customers_email'), 'customers', ['email'], unique=True)
    


def downgrade() -> None:
    """Downgrade schema."""
    
    op.drop_index(op.f('ix_customers_email'), table_name='customers')
    op.drop_table('customers')
   
