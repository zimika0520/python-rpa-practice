from typing import Literal
from pydantic import BaseModel, ValidationError

class Analysis(BaseModel):
    cause:str
    severity:Literal["low", "medium", "high"]
    suggestion:str

samples=[
{"cause": "网络超时", "severity": "high", "suggestion": "重试"},                 # 1ok
{"cause": "网络超时", "severity": "high"},                                      # 2 not ok
{"cause": "网络超时", "severity": "critical", "suggestion": "重试"},             # 3ok
{"cause": "网络超时", "severity": "HIGH", "suggestion": "重试"},                 # 4 not ok
{"cause": "网络超时", "severity": "low", "suggestion": "重试", "foo": 1},        # 5 not ok
{"cause": 123, "severity": "low", "suggestion": "重试"},                         # 6 not ok
]

for i,data in enumerate(samples,start = 1):
    try:
        result = Analysis.model_validate(data)
        print(i,"pass", result)
    except ValidationError as e:
        for err in e.errors():
            print(i,err["loc"][0], err["msg"])