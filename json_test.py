import json

package = {"id": "player1", "x": 100, "y": 200, "hp": 5}

# 打包成字串(純文字)

# ===== 序列化 ===== 
string_data = json.dumps(package)
print("轉換後的字串是：", repr(string_data))
# print("序列化後，可以取值嗎？", string_data['id']) # 無法對 string 取 key 得 value

# ===== 反序列化 ===== 
myJson = json.loads(string_data)
print("反序列化後，取值：", myJson['id'])