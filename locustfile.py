from locust import HttpUser, task, between


class TaskManagerUser(HttpUser):

    wait_time = between(1, 3)

    @task
    def login_page(self):
        self.client.get("/")

    @task
    def register_page(self):
        self.client.get("/register")

    @task
    def api_tasks(self):
        self.client.get("/api/tasks")