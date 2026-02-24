from locust import HttpUser, task, between


class GudliftUser(HttpUser):
    wait_time = between(0.5, 1.5)

    @task(3)
    def load_index(self):
        # Objectif: < 5s
        self.client.get("/")

    @task(1)
    def purchase_places(self):
        # Objectif: < 2s
        self.client.post(
            "/purchasePlaces",
            data={
                "competition": "Spring Festival",
                "club": "Simply Lift",
                "places": "1",
            },
        )
