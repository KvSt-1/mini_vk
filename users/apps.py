from django.apps import AppConfig


class MiniVkConfig(AppConfig):
    name = 'users'

    def ready(self):
        from . import signals
