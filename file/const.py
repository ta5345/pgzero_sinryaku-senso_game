""" 定数定義
"""
import pygame

# 敵
ENEMY_WIDTH = 20            # 幅
ENEMY_HEIGHT = 10           # 高さ
ENEMY_GAP = 30              # 間隔
NUM_ENEMY = 10              # 艦数
# 各種高さ
MAIN_SPACE_HEIGHT = 320             # 中央領域高さ
LAUNCHER_SPACE_HEIGHT = 50          # 発射台移動高さ
GAME_HEIGHT = ENEMY_HEIGHT + MAIN_SPACE_HEIGHT + LAUNCHER_SPACE_HEIGHT      # ゲーム領域高さ
TEXT_INFO_SPACE_HEIGHT = 30         # 説明文字列表示高さ
#
SCREEN_WIDTH = ENEMY_GAP + NUM_ENEMY * (ENEMY_WIDTH + ENEMY_GAP)        # 幅
SCREEN_HEIGHT = GAME_HEIGHT + TEXT_INFO_SPACE_HEIGHT                    # 高さ
GAME_TITLE = "AGGRESSIVE WAR GAME V1"
# 敵 爆弾
E_BOMB_WIDTH = 3                        # 幅
E_BOMB_HEIGHT = 8                       # 高さ
# 指定法：先頭数字：敵の残り数がこの数以下で採用　後の2個はrandomの最小、最大
E_BOMB_INTERVAL_RANGE = [(8, (60, 150)), (5, (50, 120)), (3, (40, 80)), (1, (20, 30))]       # 発射間隔
E_BOMB_SPEED_RANGE = [(8, (1, 5)), (6, (2, 5)), (4, (3, 5)), (2, (4, 5)), (1, (8, 10))]        # スピード
# 発射台
L_BASE_WIDTH = 40                       # 幅
L_BASE_HEIGHT = 4                       # 高さ
L_BASE_START_X = (SCREEN_WIDTH - L_BASE_WIDTH) // 2     # 開始位置 X
L_BASE_START_Y = GAME_HEIGHT - L_BASE_HEIGHT            # 開始位置 Y
# 発射台 移動ピッチ
L_BASE_NOTCH_1_X = 10           # 横方向 (キー押下時)
L_BASE_NOTCH_1_Y = 4            # 縦方向 (キー押下時)
L_BASE_NOTCH_2_X = 4            # 横方向 (キー押し続け時)
L_BASE_NOTCH_2_Y = 4            # 縦方向 (キー押し続け時)
NUM_L_BASE_ALIVE = 3            # 生存可能数 (敵爆弾が発射台に命中できる数)
# ミサイル
MISSILE_WIDTH = 8               # 幅
MISSILE_HEIGHT = 20             # 高さ
MISSILE_SPEED = 5               # スピード
# ゲーム状況表示文字
TEXT_INFO_FONT = None                   # Font種類
TEXT_INFO_FONT_SIZE = 24                # Font高さ
TEXT_INFO_X = 10                        # 表示位置　X
TEXT_INFO_Y = SCREEN_HEIGHT - 28        # 表示位置　Y
# 色
COLOR_BK_GROUND = "Green"                    # 背景
COLOR_ENEMY = pygame.Color("Blue")          # 敵
COLOR_E_BOMB = [pygame.Color("Blue"), pygame.Color("Red")]           # 爆弾
COLOR_L_BASE = pygame.Color("Black")        # 発射台
COLOR_MISSILE = pygame.Color("Orange")      # ミサイル
COLOR_TXT_INFO_1 = pygame.Color("Black")    # 文字 ゲーム中
COLOR_TXT_INFO_2 = pygame.Color("Red")      # 文字 ゲーム以外
