from django.db import migrations


class Migration(migrations.Migration):
    dependencies = [("doe", "0011_feedback_attachment_content_type_and_more")]

    operations = [
        migrations.RemoveConstraint(
            model_name="result", name="result_response_between_0_and_100"
        ),
    ]
