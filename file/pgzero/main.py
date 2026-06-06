import pgzrun

from const import (SCREEN_WIDTH, SCREEN_HEIGHT,
                   NUM_L_BASE_ALIVE,
                   COLOR_BK_GROUND, COLOR_ENEMY, COLOR_L_BASE, COLOR_MISSILE,
                   TEXT_INFO_X, TEXT_INFO_Y, TEXT_INFO_FONT_SIZE)
from casts import Enemies, LaunchBase
from main_sub_func import disp_text, MeasureTime


# WIDTH = 400
# HEIGHT = 400
WIDTH = SCREEN_WIDTH
HEIGHT = SCREEN_HEIGHT
FPS = 30  # 指定しても採用されない !!!

enemies = Enemies()                 # 敵
enemies.start()
l_base = LaunchBase()               # 発射基地
l_base.start()
#
rect_arr_e_bomb = []                # 爆弾作図Rect
#
text_attr = (str, 0)                # ゲーム状況テキスト
game_stage = 0                      # ゲームステージ
g_count = 0                         # ゲームカウント
alive_count = NUM_L_BASE_ALIVE      # 発射基地生き残りカウンタ
alive_enemy = 0                     # 敵 数
MeasureTime.start()                 # 時間計測


# 画面描画の処理
def draw():
    global game_stage, g_count, alive_count

    def draw_rects(rect_arr):
        """ 配列内 Rect 作図
        """
        for (a_rect, color) in rect_arr:
            draw_a_rect(a_rect, color)

    def draw_a_rect(a_rect, color):
        """ Rect 作図
        """
        if a_rect is not None:
            screen.draw.filled_rect(a_rect, color)
    #
    screen.fill(COLOR_BK_GROUND)  # 背景色: 白
    # 作図
    draw_rects([(val[0], COLOR_ENEMY) for val in enemies.enemy_arr])        # 敵
    draw_a_rect(l_base.rect, COLOR_L_BASE)                                  # 発射台
    draw_a_rect(l_base.get_missile_rect(), COLOR_MISSILE)                   # ミサイル
    draw_rects(rect_arr_e_bomb)                                             # 爆弾
    #
    (teext_msg, text_color) = text_attr
    screen.draw.text(teext_msg, (TEXT_INFO_X, TEXT_INFO_Y), fontsize=TEXT_INFO_FONT_SIZE, color=text_color)


def on_key_down(key):
    global game_stage, g_count, alive_count
    # print(f"Key in {game_stage=}")

    if key == keys.SPACE:
        if game_stage == 1:
            l_base.missile_firing()
        else:
            enemies.all_bomb_clear()
            enemies.start()
            l_base.start()
            #
            game_stage = 1
            g_count = 0
            alive_count = NUM_L_BASE_ALIVE
            MeasureTime.start()
    else:
        l_base.move_1(key)


def update():
    global game_stage, g_count, alive_enemy, alive_count
    global rect_arr_e_bomb, text_attr

    if game_stage == 0:               # 開始前
        g_count = 0
        rect_arr_e_bomb = []
    elif game_stage == 1:             # ゲーム中
        l_base.move_2(keyboard)
        #
        g_count += 1
        is_coll, rect_arr_e_bomb = enemies.draw_bomb(g_count, l_base.get_rect())
        if is_coll:         # 爆弾が発射基地に命中したか
            alive_count -= 1
            enemies.change_e_bomb_color()
        l_base.missile_move()
        alive_enemy = enemies.check_collision_by_missile(l_base.get_missile_rect())
        #
        if (alive_enemy == 0) or (alive_count == 0):
            game_stage = 2
    elif game_stage == 2:             # 結果表示
        pass
    else:
        pass
    #
    text_attr = disp_text(game_stage, alive_count, alive_enemy, MeasureTime())


pgzrun.go()
