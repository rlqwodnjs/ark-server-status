import a2s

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

for name, port in servers:
    print(f"\n[{name}]")
    try:
        info = a2s.info((IP, port), timeout=8)
        players = a2s.players((IP, port), timeout=8)

        print("A2S 인원:", info.player_count)
        print("플레이어 목록 인원:", len(players))
        print("최대 인원:", info.max_players)

    except Exception as e:
        print("조회 실패:", str(e))
