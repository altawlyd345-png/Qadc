"""One WALIBRA app, two roles. Launcher: catches startup errors and shows them instead of a blank white screen."""
import traceback
import crashguard
crashguard.install()
try:
    import role
    r = role.get_role()
    if r == "sender":
        import sender_app          # runs the app on import
    elif r == "receiver":
        import receiver_app        # runs the app on import
    else:
        import role_picker         # first start: choose the role
except Exception:
    crashguard.show_error("WALIBRA - خطأ عند التشغيل", traceback.format_exc())
