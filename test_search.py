from memorytools import search
notes = ["港に着いた", "図書館に寄った", "港で船を見た"]
result = search(notes,"港")
assert result == ["港に着いた", "港で船を見た"]
result = search(notes, "駅")
assert result == []
print("検索テスト成功")