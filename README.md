# Python_Socket_connect_W6_Cola

以 UDP Socket 搭配 Pygame 實作雙人座標同步的小型示範。兩個執行中的程式會互傳自己的座標與狀態，並在畫面上即時呈現對方的位置與背景顏色。

## 功能特色
- UDP 非阻塞傳輸，避免遊戲迴圈卡住
- JSON 序列化/反序列化玩家狀態
- 60 FPS 即時更新與渲染
- 背景顏色同步（完整版本）

## 執行方式
### 1) 單機測試（自傳自收）
```bash
python sync_player.py
```
預設傳送目標為 `127.0.0.1:5000`。

### 2) 雙人連線（互傳座標）
```bash
python w6_sync_player_complete.py
```
啟動後輸入對方 IP（或直接 Enter 使用 127.0.0.1 測試）。

## 需求
- Python 3.x
- pygame

## 架構圖（Mermaid）
```mermaid
flowchart LR
  subgraph A[Player A]
    A1[Pygame 遊戲迴圈]
    A2[封包序列化 JSON]
    A3[UDP sendto]
    A4[UDP recvfrom]
    A5[JSON 反序列化]
  end

  subgraph B[Player B]
    B1[Pygame 遊戲迴圈]
    B2[封包序列化 JSON]
    B3[UDP sendto]
    B4[UDP recvfrom]
    B5[JSON 反序列化]
  end

  A1 --> A2 --> A3 -->|UDP 5000| B4 --> B5 --> B1
  B1 --> B2 --> B3 -->|UDP 5000| A4 --> A5 --> A1
```

## 封包格式
```json
{
  "x": 100,
  "y": 200,
  "bg": [30, 30, 50]
}
```

## 檔案說明
- `sync_player.py`：基礎版（目標 IP 固定為 127.0.0.1）
- `w6_sync_player_complete.py`：完整雙人同步版本（可輸入對方 IP）
- `w6_sync_player_student_5001.py` / `w6_sync_player_student_5002.py`：學生練習模板
- `json_test.py`：JSON 序列化示範
- `test.py`：最小化測試腳本
