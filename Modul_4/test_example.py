import test_restful_booker


class TestModul4():
    def test_google(self):
        response = requests.get("https://www.google.com")
        assert response.status_code == 200

    