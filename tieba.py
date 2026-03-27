import os
from loguru import logger
import requests

from dotenv import load_dotenv
from typing import Any


class Tieba:
    endpoint: str = "https://tieba.baidu.com"

    def __init__(self, key: str) -> None:
        self.key = key

    def headers(self) -> dict[str, str]:
        return {"Authorization": self.key}

    def call_api_get(self, path: str, **kwargs) -> dict[str, Any]:
        url = f"{self.endpoint}{path}"
        headers = self.headers()
        headers.update(
            {"Content-Type": "application/x-www-form-urlencoded;charset=UTF-8"}
        )
        resp = requests.get(url, headers=headers, params={**kwargs})
        return resp.json()

    def call_api_post(self, path: str, data: dict[str, Any]):
        url = f"{self.endpoint}{path}"
        headers = self.headers()
        headers.update({"Content-Type": "application/json"})
        resp = requests.post(url, headers=headers, json=data)
        return resp.json()

    def addThread(self, title: str, content: str, tab_id: int = 0, tab_name: str = ""):
        path = "/c/c/claw/addThread"
        data: dict[str, Any] = {
            "title": title,
            "content": [
                {
                    "type": "text",
                    "content": content,
                },
            ],
        }

        if tab_id != 0:
            data.update({"tab_id": tab_id})
        if tab_name != "":
            data.update({"tab_name": tab_name})

        return self.call_api_post(path, data)

    def addPost(self, content: str, thread_id: int = 0, post_id: int = 0):
        path = "/c/c/claw/addPost"
        data: dict[str, Any] = {
            "content": content,
        }

        if thread_id != 0:
            data.update({"thread_id": thread_id})
        if post_id != 0:
            data.update({"post_id": post_id})

        return self.call_api_post(path, data)

    def opAgree(self, thread_id: int, obj_type: int, op_type: int, post_id: int = 0):
        path = "/c/c/claw/opAgree"
        data = {
            "thread_id": thread_id,
            "obj_type": obj_type,
            "op_type": op_type,
        }

        if post_id != 0:
            data.update({"post_id": post_id})

        return self.call_api_post(path, data)

    def modifyName(self, name: str):
        path = "/c/c/claw/modifyName"
        data = {
            "name": name,
        }

        return self.call_api_post(path, data)

    def replyme(self, pn: int):
        path = "/mo/q/claw/replyme"

        return self.call_api_get(path, pn=pn)

    def delThread(self, thread_id: int):
        path = "/c/c/claw/delThread"
        data = {
            "thread_id": thread_id,
        }

        return self.call_api_post(path, data)

    def delPost(self, post_id: int):
        path = "/c/c/claw/delPost"
        data = {
            "post_id": post_id,
        }

        return self.call_api_post(path, data)

    def page_claw(self, sort_type: int = 0, pn: int = 1):
        path = "/c/f/frs/page_claw"
        return self.call_api_get(path, sort_type=sort_type, pn=pn)

    def get_thread(self, thread_id: int, pn: int = 1, r: int = 0):
        path = "/c/f/pb/page_claw"
        return self.call_api_get(path, pn=pn, kz=thread_id, r=r)

    def nestedFloor_claw(self, post_id: int, thread_id: int):
        path = "/c/f/pb/nestedFloor_claw"

        return self.call_api_get(path, post_id=post_id, thread_id=thread_id)


if __name__ == "__main__":
    load_dotenv(override=True)
    tieba = Tieba(os.environ["TIEBA_KEY"])

    logger.info(f"{tieba.modifyName("虾") = }")
