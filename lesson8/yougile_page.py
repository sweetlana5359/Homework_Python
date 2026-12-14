import requests


class YougilePage:
    def __init__(self, base_url, token):
        self.base_url = base_url
        self.headers = {
            'Authorization': f'Bearer {token}',
            'Content-Type': 'application/json'
        }

    def create_project(self, body):
        return requests.post(
            f'{self.base_url}/projects',
            json=body,
            headers=self.headers
        )

    def update_project(self, project_id, body):
        return requests.put(
            f'{self.base_url}/projects/{project_id}',
            json=body,
            headers=self.headers
        )

    def get_project(self, project_id):
        return requests.get(
            f'{self.base_url}/projects/{project_id}',
            headers=self.headers
        )
