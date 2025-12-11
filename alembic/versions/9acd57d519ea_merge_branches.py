"""merge branches

Revision ID: 9acd57d519ea
Revises: 1cde2eccd5ae, e1782ac4dc0c
Create Date: 2025-12-09 11:54:42.778722

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9acd57d519ea'
down_revision: Union[str, Sequence[str], None] = ('1cde2eccd5ae', 'e1782ac4dc0c')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
