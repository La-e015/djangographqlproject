from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [
        # Leave whatever migration is already listed here alone!
        ("inventory", "0001_initial"),
    ]

    operations = [
        migrations.RunSQL(
            sql="ALTER TABLE inventory_product ADD COLUMN IF NOT EXISTS owner_id bigint;",
            reverse_sql="ALTER TABLE inventory_product DROP COLUMN IF EXISTS owner_id;",
        ),
    ]
