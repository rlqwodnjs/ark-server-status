import a2s
from datetime import datetime, timezone, timedelta

IP = "49.173.212.227"

servers = [
    ("The Island", 28012),
    ("Aberration", 28014),
    ("Ragnarok", 28010),
    ("The Center", 28018),
    ("Valguero", 28020),
    ("Extinction", 28016),
    ("Scorched Earth", 28022),
]

kst = timezone(timedelta(hours=9))
now = datetime.now(kst).strftime("%Y-%m-%d %H:%M:%S")

lines = [
    "ARK 공식서버 Nowipe 5X 현황",
    "조회 시간: " + now,
    "=" * 40
]

total = 0

for name, port in servers:
    lines.append(f"\n[{name}]")
    try:
        info = a2s.info((IP, port), timeout=8)
        players = info.player_count
        maximum = info.max_players
        total += players
        lines.append(f"현재 인원: {players}/{maximum}명")
        lines.append("상태: 온라인")
    except Exception:
        lines.append("상태: 조회 실패")

lines.append("\n" + "=" * 40)
lines.append(f"전체 확인 인원: {total}명")

with open("서버현황.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print("\n".join(lines))
