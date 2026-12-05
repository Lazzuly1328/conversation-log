from memorytools import search, restore, save

state = restore()
notes = state["記録"]

while True:
    action = input("操作を選んでください（追加／検索／終了）：").strip()
    if action == "追加":
        note = input("新しいメモ：").strip()
        if note:
            notes.append(note)
            save(state)
            print("保存しました")
        else:
            print("メモが空です")
    elif action == "検索":
        keyword = input("検索語：").strip()
        if keyword:
            results = search(notes, keyword)
            if results:
                for result in results:
                    print(result)
            else:
                print("該当なし")
        else:
            print("検索語が空です")
    elif action == "終了":
        print("終了します")
        break
    else:
        print("追加／検索／終了　のいずれかを入力して下さい")