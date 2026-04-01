from django.conf import settings
from django.core.mail import send_mail


def send_confirmation_code(user, confirmation_code) -> None:
        send_mail(
                subject="Подтвердите регистрацию",
                message=(
                        f'Дорогой, {user.username}!\n\n'
                        f'Ваш код подтверждения: {confirmation_code}'
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[user.email]
        )
