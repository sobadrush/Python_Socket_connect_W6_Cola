import socket
import json
import pygame
import sys

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Week 6 - 雙人座標同步")
clock = pygame.time.Clock()

# 宣告自己跟敵人的初始座標
my_x, my_y = 100, 100
enemy_x, enemy_y = -100, -100  # 一開始對方在畫面外

# 建立 Socket
# AF_INET: 指定我們常用的 ip 格式
# SOCK_DGRAM: 指定 UDP
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", 5000)) # http://192.168.1.117:5000
sock.setblocking(False) # 把 socket 管內打通

TARGET_IP = "127.0.0.1" # 對方的 ip

# 遊戲主迴圈
while True:
  screen.fill((30, 30, 50)) # 深色背景
  
  # --- A. 接收對方的資料 ---
  try:
    data, addr = sock.recvfrom(1024)
    # 拆開看對方傳了什麼(json.loads 反序列化，組回對方發送過來的資料)
    enemy_package = json.loads(data.decode())
    enemy_x = enemy_package['x']
    enemy_y = enemy_package['y']
  except BlockingIOError:
    pass # 我們把對方沒有傳訊息過來當成正常現象
  except json.JSONDecodeError:
    pass # 防止有人亂傳不是 JSON 格式的垃圾訊息導致閃退
    
  # --- B. 處理遊戲事件與玩家輸入 ---
  for event in pygame.event.get():
      if event.type == pygame.QUIT:
          pygame.quit()
          sys.exit()