import json

class JSONInputError(Exception):
    pass

def parse_json_input(raw: str):
    raw = (raw or "").strip()
    if raw == "":
        return {}
    try:
        data = json.loads(raw)
        if not isinstance(data, dict):
            raise JSONInputError("O JSON deve ser um objeto. Ex: {\"nome\": \"Ana\"}")
        return data
    except json.JSONDecodeError as e:
        raise JSONInputError(f"JSON inválido: {e.msg}") from e
