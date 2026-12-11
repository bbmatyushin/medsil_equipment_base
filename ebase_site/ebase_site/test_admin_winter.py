from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class AdminWinterDecorationsTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.staff = get_user_model().objects.create_user(
            username="winter", is_staff=True
        )

    def test_winter_decorations_follow_flag_on_admin_and_login(self):
        for enabled in (True, False):
            with (
                self.subTest(enabled=enabled),
                self.settings(ADMIN_WINTER_DECORATIONS=enabled),
            ):
                self.client.logout()
                login = self.client.get(reverse("admin:login"))
                self.client.force_login(self.staff)
                index = self.client.get(reverse("admin:index"))

                assert_marker = (
                    self.assertContains if enabled else self.assertNotContains
                )
                for response in (login, index):
                    assert_marker(response, "winter-header.css")
                    assert_marker(response, "winter-tree.svg")
                assert_marker(login, 'class="winter-header__flake"')
                for marker in (
                    'class="winter-admin-header"',
                    'id="winter-snow-toggle"',
                    'class="winter-snow"',
                    "localStorage.getItem('winter-snow')",
                ):
                    assert_marker(index, marker)
