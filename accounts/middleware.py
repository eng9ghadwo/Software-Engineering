from .models import Notification


class UnreadNotificationsMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.unread_notifications_count = 0

        if request.user.is_authenticated:
            request.unread_notifications_count = Notification.objects.filter(
                user=request.user,
                is_read=False,
            ).count()

        response = self.get_response(request)

        return response