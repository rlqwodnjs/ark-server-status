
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

def get_server_data(name, server_id):
    url = f"https://www.battlemetrics.com/_api/servers/{server_id}/player-count-history"

    now = datetime.now(timezone.utc)
    start = now - timedelta(days=1)

    params = {
        "start": start.isoformat(timespec="milliseconds").replace("+00:00", "Z"),
        "stop": now.isoformat(timespec="milliseconds").replace("+00:00", "Z"),
        "resolution": 30,
    }

    response = requests.get(
        url,
        params=params,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=20
    )
    response.raise_for_status()

    data = response.json().get("data", [])
    if not data:
        raise ValueError("기록 없음")

    latest = max(
        data,
        key=lambda x: x["attributes"]["timestamp"]
    )["attributes"]

    timestamp = datetime.fromisoformat(
        latest["timestamp"].replace("Z", "+00:00")
    ).astimezone(KST)

    return latest["value"], timestamp


def main():
    lines = [
        "ARK 공식서버 Nowipe 5X 현황",
        f"조회 시간: {datetime.now(KST):%Y-%m-%d %H:%M:%S}",
        "========================================",
        ""
    ]

    total = 0

    for name, server_id in SERVERS.items():
        lines.append(f"[{name}]")

        try:
            players, timestamp = get_server_data(name, server_id)
            total += players

            lines.append(f"최근 기록 인원: {players}명")
            lines.append(f"기록 시각: {timestamp:%Y-%m-%d %H:%M}")
            lines.append("상태: 조회 성공")

        except Exception as error:
            lines.append("상태: 조회 실패")
            lines.append(f"오류: {error}")

        lines.append("")

    lines.extend([
        "========================================",
        f"전체 기록 인원: {total}명"
    ])

    with open("서버현황.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(lines))


if __name__ == "__main__":
    main()
