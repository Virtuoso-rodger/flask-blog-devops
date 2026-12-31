import app as blog_app


def test_home_page():
    client = blog_app.app.test_client()
    res = client.get("/")
    assert res.status_code == 200
    assert b"Cloud Blog" in res.data


def test_health_endpoint():
    client = blog_app.app.test_client()
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json()["status"] == "ok"


def test_create_post_flow():
    client = blog_app.app.test_client()
    res = client.post(
        "/create",
        data={"title": "Test Post", "author": "Tester", "body": "Hello from pytest"},
        follow_redirects=True,
    )
    assert res.status_code == 200
    assert b"Test Post" in res.data
