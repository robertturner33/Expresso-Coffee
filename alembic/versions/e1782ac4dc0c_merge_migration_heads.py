"""merge_migration_heads

Revision ID: e1782ac4dc0c
Revises: 169a714a4b7e, a8c4ddd880b4
Create Date: 2025-12-01 14:47:41.662105

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'e1782ac4dc0c'
down_revision: Union[str, Sequence[str], None] = ('169a714a4b7e', 'a8c4ddd880b4')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
