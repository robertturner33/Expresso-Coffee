"""add timestamps to drinks

Revision ID: f5b7376691e9
Revises: 5c96e1391aa2
Create Date: 2025-11-06 14:11:50.578006

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f5b7376691e9'
down_revision: Union[str, Sequence[str], None] = '5c96e1391aa2'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
