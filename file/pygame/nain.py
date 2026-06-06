"""
"""
import pygame
import sys
from const import (SCREEN_WIDTH, SCREEN_HEIGHT, GAME_TITLE,
                   NUM_L_BASE_ALIVE,
                   COLOR_BK_GROUND, COLOR_ENEMY, COLOR_L_BASE, COLOR_MISSILE,
                   TEXT_INFO_X, TEXT_INFO_Y, TEXT_INFO_FONT, TEXT_INFO_FONT_SIZE)
from casts import Enemies, LaunchBase
from main_sub_func import disp_text, MeasureTime


screen = None


def g_main():
    global screen

    pygame.init()
    #
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption(GAME_TITLE)
    #
    clock = pygame.time.Clock()
    font = pygame.font.Font(TEXT_INFO_FONT, TEXT_INFO_FONT_SIZE)
    #
    enemies = Enemies()     # 敵
    enemies.start()
    l_base = LaunchBase()  # 発射基地
    l_base.start()
    #
    game_stage = 0                      # ゲームステージ
    g_count = 0                         # ゲームカウント
    alive_count = NUM_L_BASE_ALIVE      # 発射基地生き残りカウンタ
    MeasureTime.start()                 # 時間計測
    #
    while True:
        # Key In
        for event in pygame.event.get():  # 終了処理
            is_exit = check_event(event)
            if is_exit:
                pygame.quit()
                sys.exit()
            else:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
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
                        l_base.move_1(event.key)
        keys = pygame.key.get_pressed()
        l_base.move_2(keys)
        #
        screen.fill(COLOR_BK_GROUND)
        g_count += 1
        is_coll, rect_arr_e_bomb = enemies.draw_bomb(g_count, l_base.get_rect())
        if is_coll:  # 爆弾が発射基地に命中したか
            alive_count -= 1
            enemies.change_e_bomb_color()
        l_base.missile_move()
        alive_enemy = enemies.check_collision_by_missile(l_base.get_missile_rect())
        #
        if (alive_enemy == 0) or (alive_count == 0):
            game_stage = 2
        # 作図
        draw_rects([(val[0], COLOR_ENEMY) for val in enemies.enemy_arr])        # 敵
        draw_a_rect(l_base.rect, COLOR_L_BASE)                                  # 発射台
        draw_a_rect(l_base.get_missile_rect(), COLOR_MISSILE)                   # ミサイル
        draw_rects(rect_arr_e_bomb)                                             # 爆弾
        #
        (teext_msg, text_color) = disp_text(game_stage, alive_count, alive_enemy, MeasureTime())
        text = font.render(teext_msg, True, text_color)
        screen.blit(text, (TEXT_INFO_X, TEXT_INFO_Y))
        #
        pygame.display.update()
        clock.tick(30)


def draw_rects(rect_arr):
    """ 配列内 Rect 作図
    """
    for (a_rect, color) in rect_arr:
        draw_a_rect(a_rect, color)


def draw_a_rect(a_rect, color):
    """ Rect 作図
    """
    if a_rect is not None:
        pygame.draw.rect(screen, color, a_rect)


def check_event(event):
    """ イベントチェック ベース部分

    Args:
        event (event): イベント
    Returns:
        is_exit (bool): True:ゲーム終了
    """
    is_exit = False
    if event.type == pygame.QUIT:
        is_exit = True
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_ESCAPE:
            is_exit = True
        else:
            is_exit = False
    return is_exit


if __name__ == "__main__":
    g_main()
