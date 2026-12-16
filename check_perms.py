from django.test import Client
from apps.testapp.models import CustomUser

R = CustomUser.Role


def get_user(email, role):
    u, created = CustomUser.objects.get_or_create(email=email, defaults={"role": role})
    if created:
        u.set_unusable_password()
    u.role = role
    u.is_active = True
    u.save()
    return u


# кого проверяем: (название, пользователь или None для анонима)
actors = [
    ("anonymous", None),
    ("admin", CustomUser.objects.get(email="kama@gmail.com")),
    ("moderator", get_user("moderator@test.com", R.MODERATOR)),
    ("user", get_user("user@test.com", R.USER)),
    ("client", CustomUser.objects.get(email="client@test.com")),
]

# ожидаемые коды: (admin-panel, user-dashboard)
expected = {
    "anonymous": (403, 403),
    "admin": (200, 403),
    "moderator": (403, 403),
    "user": (403, 200),
    "client": (403, 403),
}

fails = 0
for name, user in actors:
    c = Client(HTTP_HOST="127.0.0.1")
    if user:
        c.force_login(user)
    codes = (c.get("/admin-panel/").status_code, c.get("/user-dashboard/").status_code)
    good = codes == expected[name]
    fails += not good
    print("OK  " if good else "FAIL", f"{name:10} role={getattr(user, 'role', '-'):10} admin-panel={codes[0]} user-dashboard={codes[1]}")

# тексты успешных ответов
c = Client(HTTP_HOST="127.0.0.1")
c.force_login(actors[1][1])
print("admin-panel body:", c.get("/admin-panel/").json())
c.force_login(actors[3][1])
print("user-dashboard body:", c.get("/user-dashboard/").json())
print("ALL PASSED" if not fails else f"{fails} FAILED")
