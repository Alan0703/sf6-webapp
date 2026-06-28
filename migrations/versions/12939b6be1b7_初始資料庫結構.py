"""舊版結構已淘汰（no-op）

資料庫已改為規格書 5 表架構，實際建表由 0001_spec_schema 負責。
此檔保留為空遷移，避免 Alembic 出現多個 head。

Revision ID: 12939b6be1b7
Revises: 0001_spec_schema
Create Date: 2026-04-05 13:57:34

"""

revision = '12939b6be1b7'
down_revision = '0001_spec_schema'
branch_labels = None
depends_on = None


def upgrade():
    pass


def downgrade():
    pass
