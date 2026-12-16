from .models import Notification


def navigation_context(request):
    if not request.user.is_authenticated:
        return {"unread_notification_count": 0, "recent_notifications": []}
    unread = request.user.notifications.filter(is_read=False)
    return {
        "unread_notification_count": unread.count(),
        "recent_notifications": unread.select_related("fault_report")[:5],
    }
