"""add created_at/updated_at to drinks

Revision ID: 1db1f2315b44
Revises: f5b7376691e9
Create Date: 2025-11-06 14:34:57.253927

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1db1f2315b44'
down_revision: Union[str, Sequence[str], None] = 'f5b7376691e9'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # created_at
    op.add_column(
        "drinks",
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
    )
    # updated_at
    op.add_column(
        "drinks",
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
    )

def downgrade() -> None:
    op.drop_column("drinks", "updated_at")
    op.drop_column("drinks", "created_at")