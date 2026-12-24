import pytest
from django.contrib.auth.views import redirect_to_login
from django.urls import URLResolver, get_resolver

# Pages anyone may open. Adding one is a security decision: see docs/SECURITY.md.
PUBLIC = {"login"}


def patterns(resolver):
    for entry in resolver.url_patterns:
        if isinstance(entry, URLResolver):
            yield from patterns(entry)
        else:
            yield entry


def test_every_page_needs_sign_in_unless_listed():
    open_pages = {
        p.name or str(p.pattern)
        for p in patterns(get_resolver())
        if not getattr(p.callback, "login_required", True)
    }
    assert open_pages == PUBLIC


@pytest.mark.django_db
def test_signed_out_visitor_is_sent_to_sign_in(client):
    response = client.get("/")
    assert response.status_code == 302
    assert response.url == redirect_to_login("/").url


@pytest.mark.django_db
def test_sign_in_never_redirects_to_another_site(client, person):
    response = client.post(
        "/sign-in/",
        {"username": "sam", "password": "a-long-test-password", "next": "https://evil.example/"},
    )
    assert response.url == "/"


@pytest.mark.django_db
def test_pages_carry_a_strict_content_policy(client):
    policy = client.get("/sign-in/")["Content-Security-Policy"]
    assert "default-src 'none'" in policy
    assert "unsafe-inline" not in policy
