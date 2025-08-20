import re

from django.core.exceptions import ValidationError


class CustomPasswordValidator:
    def validate(self, password, user=None):
        if all(
            (
                re.search("[0-9]", password),
                re.search("[a-z]", password),
                re.search("[A-Z]", password),
            ),
        ):
            return
        raise ValidationError("パスワードには小文字、大文字、数字を含めてください")

    def get_help_text(self):
        return "パスワードには小文字、大文字、数字を含めてください"
