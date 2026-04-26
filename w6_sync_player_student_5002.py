import socket
import json
import pygame
import sys

# === 1. 面板與網路初始化 ===
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Week 6 - 雙人座標同步 (學生版)-5002")
clock = pygame.time.Clock()

my_x, my_y = 100, 100
enemy_x, enemy_y = -100, -100  # 一開始對方在畫面外

# 建立 UDP 連線
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", 5000))

# ==========================================
# TODO 1: 設定 socket 為非阻塞模式 (Non-blocking)
# 提示: 使用 sock.setblocking(...)
sock.setblocking(False)
# ==========================================



# 測試用：請輸入同學的 IP，如果沒有同學可改為 "127.0.0.1" 測試自己傳給自己
TARGET_IP = input("請輸入對方 IP (Enter 預設 127.0.0.1): ")
if not TARGET_IP:
    TARGET_IP = "127.0.0.1"

print(f"連線成功！準備將座標同步給 {TARGET_IP}")

# === 2. 遊戲主迴圈 ===
while True:
    screen.fill((30, 30, 50))  # 深色背景

    # --- A. 接收對方的資料 ---
    # ==========================================
    # TODO 2: 嘗試接收對方的資料，並更新 enemy_x 與 enemy_y
    # 提示:
    # try:
    #     data, addr = sock.recvfrom(1024)
    #     ... (反序列化解包 data.decode())
    # except BlockingIOError:
    #     pass
    # except json.JSONDecodeError:
    #     pass
    # ==========================================
    
    
    # --- B. 處理遊戲事件與玩家輸入 ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # 鍵盤控制自己移動
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:  my_x -= 5
    if keys[pygame.K_RIGHT]: my_x += 5
    if keys[pygame.K_UP]:    my_y -= 5
    if keys[pygame.K_DOWN]:  my_y += 5

    # --- C. 繪圖階段 ---
    # 畫自己 (藍色)
    pygame.draw.rect(screen, (59, 130, 246), (my_x, my_y, 40, 40))
    # 畫對手 (綠色)
    pygame.draw.rect(screen, (16, 185, 129), (enemy_x, enemy_y, 40, 40))

    pygame.display.flip()
    clock.tick(60)

    # --- D. 送出自己的資料給對方 ---
    # ==========================================
    # TODO 3: 將自己的最新座標 my_x, my_y 打包成 JSON 並送出
    # 提示:
    # my_package = {"x": my_x, "y": my_y}
    # json_str = ...
    # try:
    #     sock.sendto(json_str.encode(), (TARGET_IP, 5000))
    # except OSError:
    #     pass
    # ==========================================

