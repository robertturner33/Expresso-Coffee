"""add company_name to vendors

Revision ID: afabec07e4a6
Revises: b9bfc4ade6e6
Create Date: 2025-11-06 10:09:57.184935

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'afabec07e4a6'
down_revision: Union[str, Sequence[str], None] = 'b9bfc4ade6e6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # --- CUSTOMERS: rename, do NOT add/drop ---
    with op.batch_alter_table("customers") as batch:
        batch.alter_column("firstname", new_column_name="first_name")
        batch.alter_column("lastname",  new_column_name="last_name")

    # --- VENDORS: rename companyname -> company_name ---
    with op.batch_alter_table("vendors") as batch:
        batch.alter_column("companyname", new_column_name="company_name")

def downgrade():
    with op.batch_alter_table("vendors") as batch:
        batch.alter_column("company_name", new_column_name="companyname")

    with op.batch_alter_table("customers") as batch:
        batch.alter_column("first_name", new_column_name="firstname")
        batch.alter_column("last_name",  new_column_name="lastname")
    # ### end Alembic commands ###
