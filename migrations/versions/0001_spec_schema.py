"""規格書 5 表架構（Account, Character, UsingCharacter, Skill, Form）

Revision ID: 0001_spec_schema
Revises:
Create Date: 2026-06-17

"""
from alembic import op
import sqlalchemy as sa


revision = '0001_spec_schema'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'Account',
        sa.Column('uid', sa.String(length=4), nullable=False),
        sa.Column('name', sa.String(length=12), nullable=False),
        sa.Column('pwd', sa.String(length=15), nullable=False),
        sa.Column('admin', sa.Integer(), nullable=False, server_default='0'),
        sa.CheckConstraint('admin IN (0,1)', name='CK_Account_Admin'),
        sa.PrimaryKeyConstraint('uid', name='PK_Account'),
    )
    op.create_table(
        'Character',
        sa.Column('cid', sa.String(length=2), nullable=False),
        sa.Column('name', sa.String(length=12), nullable=False),
        sa.Column('icon', sa.String(length=50), nullable=True),
        sa.PrimaryKeyConstraint('cid', name='PK_Character'),
    )
    op.create_table(
        'UsingCharacter',
        sa.Column('uid', sa.String(length=4), nullable=False),
        sa.Column('cid', sa.String(length=2), nullable=False),
        sa.Column('score', sa.Integer(), nullable=False, server_default='0'),
        sa.ForeignKeyConstraint(['uid'], ['Account.uid'], name='FK_UsingCharacter_Account',
                                ondelete='CASCADE', onupdate='CASCADE'),
        sa.ForeignKeyConstraint(['cid'], ['Character.cid'], name='FK_UsingCharacter_Character',
                                ondelete='CASCADE', onupdate='CASCADE'),
        sa.PrimaryKeyConstraint('uid', 'cid', name='PK_UsingCharacter'),
    )
    op.create_table(
        'Skill',
        sa.Column('sid', sa.String(length=3), nullable=False),
        sa.Column('cid', sa.String(length=2), nullable=False),
        sa.Column('name', sa.String(length=20), nullable=False, server_default=''),
        sa.Column('atk', sa.Integer(), nullable=False, server_default='0'),
        sa.Column('type', sa.String(length=1), nullable=False),
        sa.CheckConstraint("type IN ('A','B','C')", name='CK_Skill_Type'),
        sa.ForeignKeyConstraint(['cid'], ['Character.cid'], name='FK_Skill_Character',
                                ondelete='CASCADE', onupdate='CASCADE'),
        sa.PrimaryKeyConstraint('sid', 'cid', name='PK_Skill'),
    )
    op.create_table(
        'Form',
        sa.Column('fid', sa.String(length=4), nullable=False),
        sa.Column('text', sa.String(length=10000), nullable=True),
        sa.Column('uid', sa.String(length=4), nullable=True),
        sa.ForeignKeyConstraint(['uid'], ['Account.uid'], name='FK_Form_Account',
                                ondelete='SET NULL', onupdate='SET NULL'),
        sa.PrimaryKeyConstraint('fid', name='PK_Form'),
    )


def downgrade():
    op.drop_table('Form')
    op.drop_table('Skill')
    op.drop_table('UsingCharacter')
    op.drop_table('Character')
    op.drop_table('Account')
