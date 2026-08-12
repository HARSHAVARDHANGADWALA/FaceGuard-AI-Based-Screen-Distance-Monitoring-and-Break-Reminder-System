from plyer import notification


def show_warning(title, message):

    notification.notify(
        title=title,
        message=message,
        app_name="FaceGuard",
        timeout=5
    )