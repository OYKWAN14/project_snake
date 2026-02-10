import json

class ScoreLevel:
    def __init__(self, score: int):
        self.score = score
        self.level = ""

    def calculate_level(self):
        if self.score >= 15:
            self.level = "เทพงู"
        elif self.score >= 8:
            self.level = "ระดับกลาง"
        else:
            self.level = "มือใหม่"

    def get_result(self) -> dict:
        self.calculate_level()
        return {
            "score": self.score,
            "level": self.level
        }

def handler(request):
    body = json.loads(request.body or "{}")
    score = body.get("score", 0)

    score_level = ScoreLevel(score)
    result = score_level.get_result()

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(result)
    }