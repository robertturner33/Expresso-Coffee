"""create_drink_ingredients

Revision ID: ab12cd34ef56
Revises: 3289805af5c0
Create Date: 2025-11-18 00:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ab12cd34ef56'
down_revision: Union[str, Sequence[str], None] = '3289805af5c0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema: create association table and drop legacy column."""
    # Create association table for drinks <-> ingredients with amount/unit
    op.create_table(
        'drink_ingredients',
        sa.Column('drink_id', sa.Integer(), nullable=False),
        sa.Column('ingredient_id', sa.Integer(), nullable=False),
        sa.Column('amount', sa.Float(), nullable=False),
        sa.Column('unit', sa.String(length=16), nullable=False),
        sa.Column('id', sa.Integer(), autoincrement=True, nullable=False),
        sa.Column('created_at', sa.TIMESTAMP(), server_default=sa.text('now()'), nullable=False),
        sa.Column('updated_at', sa.TIMESTAMP(), server_default=sa.text('now()'), nullable=True),
        sa.ForeignKeyConstraint(['drink_id'], ['drinks.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['ingredient_id'], ['ingredients.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('drink_id', 'ingredient_id', name='uq_drink_ingredient'),
    )

    # Remove legacy free-form ingredients column from drinks
    try:
        op.drop_column('drinks', 'ingredients')
    except Exception:
        # If column doesn't exist in this environment, ignore
        pass


def downgrade() -> None:
    """Downgrade schema: restore drinks.ingredients and drop association table."""
    # Recreate legacy column (nullable string) on drinks
    op.add_column('drinks', sa.Column('ingredients', sa.String(), nullable=True))

    # Drop association table
    op.drop_table('drink_ingredients')
