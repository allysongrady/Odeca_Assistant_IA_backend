from django.test import SimpleTestCase


class AssistantApplicationTests(SimpleTestCase):
    def test_application_name(self):
        from django.apps import apps

        config = apps.get_app_config("starlink_assistant")

        self.assertEqual(config.name, "starlink_assistant")