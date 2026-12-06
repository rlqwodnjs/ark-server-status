import a2s
from datetime import datetime, timezone, timedelta

IP = "49.173.212.227"

SERVERS = {
    "Ragnarok": 28010,
    "The Island": 28012,
    "Aberration": 28014,
    "Extinction": 28016,
    "The Center": 28018,
    "Valguero": 28020,
    "Scorched Earth": 28022,
}

KST = timezone(timedelta(hours=9))

lines = [
    "ARK 공식서버 Nowipe 5X 현황",
    f"조회 시간: {datetime.now(KST):%Y-%m-%d %H:%M:%S}",
    "=" * 40,
]

total = 0
success = 0

for name, port in SERVERS.items():
    try:
        info = a2s.info((IP, port), timeout=8)
        players = info.player_count
        total += players
        success += 1
        lines.append(f"{name}: {players}명")
    except Exception as error:
        lines.append(f"{name}: 조회 실패")
        print(f"{name}: {error}")

lines.append("=" * 40)
lines.append(f"조회 성공: {success}/7")

if success == 7:
    lines.append(f"전체 접속 인원: {total}명")
else:
    lines.append(f"확인된 인원: {total}명 (일부 또는 전체 조회 실패)")

result = "\n".join(lines)

with open("서버현황.txt", "w", encoding="utf-8") as f:
    f.write(result)

print(result)
