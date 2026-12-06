
import requests
from datetime import datetime, timezone, timedelta

SERVERS = {
    "The Island": "41889612",
    "Aberration": "42069530",
    "Ragnarok": "41897104",
    "The Center": "41970261",
    "Valguero": "41992951",
    "Extinction": "41995246",
    "Scorched Earth": "42311011",
}

KST = timezone(timedelta(hours=9))

def check_server(name, server_id):
    url = (
        f"https://www.battlemetrics.com/_api/servers/"
        f"{server_id}/player-count-history"
    )

    params = {
        "start": "2026-12-06T00:00:00.000Z",
        "stop": "2026-12-07T23:59:59.000Z",
        "resolution": 30,
    }

    try:
        response = requests.get(url, params=params, timeout=20)

        if response.status_code != 200:
            return f"{name}: 조회 실패 (HTTP {response.status_code})"

        data = response.json().get("data", [])

        if not data:
            return f"{name}: 기록 없음"

        latest = max(
            data,
            key=lambda item: item["attributes"]["timestamp"]
        )

        attrs = latest["attributes"]
        timestamp = datetime.fromisoformat(
            attrs["timestamp"].replace("Z", "+00:00")
        ).astimezone(KST)

        return (
            f"{name}: {attrs['value']}명 "
            f"(최신 기록: {timestamp:%Y-%m-%d %H:%M})"
        )

    except Exception as error:
        return f"{name}: 오류 - {error}"

if __name__ == "__main__":
    print("ARK 서버 기록 조회 테스트")
    print("=" * 40)

    for name, server_id in SERVERS.items():
        print(check_server(name, server_id))
