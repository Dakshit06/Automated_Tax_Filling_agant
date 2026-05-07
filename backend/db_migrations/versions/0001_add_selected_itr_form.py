"""add selected_itr_form to tax_forms

Revision ID: 0001_add_selected_itr_form
Revises:
Create Date: 2026-05-05
"""

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = "0001_add_selected_itr_form"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.add_column("tax_forms", sa.Column("selected_itr_form", sa.String(length=10), nullable=True))
    op.create_index("ix_tax_forms_selected_itr_form", "tax_forms", ["selected_itr_form"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_tax_forms_selected_itr_form", table_name="tax_forms")
    op.drop_column("tax_forms", "selected_itr_form")
