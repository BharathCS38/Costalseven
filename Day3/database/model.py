from pydantic import BaseModel
from typing import List
class replies(BaseModel):
    user: str
    text: str
class Comment(BaseModel):
    user: str
    text: str
    reply: list[replies] = []

class Item(BaseModel):
    name: str
    price: float
    comment: list[Comment] = []

    class Config:
        json_schema_extra = {
            "example": {
                "name": "String",
                "price": 0,
                "comment": [
                    {
                        "user": "username",
                        "text": "comment text",
                        "reply": [{
                                "user": "reply username",
                                "text": "reply text"
                            }
                        ]
                    }
                ]
            }
        }

        