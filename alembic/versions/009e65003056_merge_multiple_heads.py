"""merge multiple heads

Revision ID: 009e65003056
Revises: c04baa7da7ee, d8f0b1ab168c
Create Date: 2025-10-31 11:37:02.264434

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '009e65003056'
down_revision: Union[str, Sequence[str], None] = ('c04baa7da7ee', 'd8f0b1ab168c')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
