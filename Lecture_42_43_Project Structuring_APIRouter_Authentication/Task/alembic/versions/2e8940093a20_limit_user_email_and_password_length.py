"""limit user email and password length

Revision ID: 2e8940093a20
Revises: 39f54ec370c4
Create Date: 2027-01-02 00:03:41.682841

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '2e8940093a20'
down_revision: Union[str, Sequence[str], None] = '39f54ec370c4'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.alter_column('users', 'email', type_=sa.String(length=100), existing_type=sa.VARCHAR(), existing_nullable=False)
    op.alter_column('users', 'hash_password', type_=sa.String(length=255), existing_type=sa.VARCHAR(), existing_nullable=False)


def downgrade() -> None:
    """Downgrade schema."""
    op.alter_column('users', 'hash_password', type_=sa.VARCHAR(), existing_type=sa.String(length=255), existing_nullable=False)
    op.alter_column('users', 'email', type_=sa.VARCHAR(), existing_type=sa.String(length=100), existing_nullable=False)
