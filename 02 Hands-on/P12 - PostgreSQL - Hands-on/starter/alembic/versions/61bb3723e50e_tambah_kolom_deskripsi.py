"""tambah kolom deskripsi

Revision ID: 61bb3723e50e
Revises: 70f5989f158e
Create Date: 2026-12-09 20:42:08.519049

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '61bb3723e50e'
down_revision: Union[str, Sequence[str], None] = '70f5989f158e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("matkul", sa.Column("deskripsi", sa.Text(), nullable=True))


def downgrade() -> None:
    op.drop_column("matkul", "deskripsi")
