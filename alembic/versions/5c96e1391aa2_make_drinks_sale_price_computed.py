"""make drinks.sale_price computed

Revision ID: 5c96e1391aa2
Revises: afabec07e4a6
Create Date: 2025-11-06 11:37:14.981939

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5c96e1391aa2'
down_revision: Union[str, Sequence[str], None] = 'afabec07e4a6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Drop existing plain column (nullable True in base)
    op.drop_column("drinks", "sale_price")

    # Re-add as a computed / generated column (Postgres)
    # NOTE: Uses Float (to match your current columns). If you later switch
    # to Numeric for money math, do another migration.
    op.add_column(
        "drinks",
        sa.Column(
            "sale_price",
            sa.Float(),
            sa.Computed("(production_cost * (1 + (mark_up_percentage / 100.0)))", persisted=True),
            nullable=False,
        ),
    )

def downgrade() -> None:
    # Revert to a regular nullable column
    op.drop_column("drinks", "sale_price")
    op.add_column("drinks", sa.Column("sale_price", sa.Float(), nullable=True))