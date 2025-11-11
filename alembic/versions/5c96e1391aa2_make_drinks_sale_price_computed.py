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
    op.add_column(
        "drinks",
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )
    op.add_column(
        "drinks",
        sa.Column("updated_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )


def downgrade() -> None:
    op.drop_column("drinks", "updated_at")
    op.drop_column("drinks", "created_at")