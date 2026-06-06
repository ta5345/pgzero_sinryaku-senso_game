""" キャスト
"""
import random
import math
import pygame
from const import (SCREEN_WIDTH, GAME_HEIGHT, LAUNCHER_SPACE_HEIGHT,
                   ENEMY_WIDTH, ENEMY_HEIGHT, ENEMY_GAP, NUM_ENEMY,
                   E_BOMB_WIDTH, E_BOMB_HEIGHT, E_BOMB_INTERVAL_RANGE, E_BOMB_SPEED_RANGE, COLOR_E_BOMB,
                   L_BASE_WIDTH, L_BASE_HEIGHT, L_BASE_START_X, L_BASE_START_Y,
                   L_BASE_NOTCH_1_X, L_BASE_NOTCH_1_Y, L_BASE_NOTCH_2_X, L_BASE_NOTCH_2_Y,
                   MISSILE_WIDTH, MISSILE_HEIGHT, MISSILE_SPEED,
                   )


class Enemies:
    """ 敵
    """
    def __init__(self):
        self.e_bomb_color_idx = 0
        self.e_bomb_color = None
        self.enemy_arr = []     # 敵リスト  要素：Rectと爆弾リストのタプル

    def start(self):
        """ 作成
        """
        self.enemy_arr = []
        for idx in range(NUM_ENEMY):
            p_x = ENEMY_GAP + idx * (ENEMY_WIDTH + ENEMY_GAP)
            p_y = 0
            rect = pygame.Rect((p_x, p_y), (ENEMY_WIDTH, ENEMY_HEIGHT))
            l_x = p_x + ENEMY_WIDTH // 2
            l_y = p_y + ENEMY_HEIGHT
            e_bomb = EnemyBombs(l_x, l_y)
            e_bomb.set_interval_speed(NUM_ENEMY)
            self.enemy_arr.append((rect, e_bomb))
        # 爆弾色 (2種類)
        self.e_bomb_color_idx = 0
        self.e_bomb_color = self.set_e_bomb_color()

    def set_e_bomb_color(self):
        """ 爆弾色セット  (2種類から)
        """
        return COLOR_E_BOMB[self.e_bomb_color_idx]

    def change_e_bomb_color(self):
        """ 爆弾色切替  (2種類から)
        """
        self.e_bomb_color_idx = 1 - self.e_bomb_color_idx
        color = self.set_e_bomb_color()
        self.e_bomb_color = color

    def draw_bomb(self, g_count, l_b_rect):
        """ 爆弾発射・作図 (爆弾の発射台との衝突チェックも実施)

        Args:
            g_count (int): ゲームカウント (発射間隔決定用)
            l_b_rect (Rect): 発射台のRect (発射角度計算用・爆弾との衝突チェック用)

        Returns:
            is_collide (bool); True:発射台に衝突した爆弾がある
            all_bomb_arr (list[tuple(rect,color)]): 全敵の全爆弾の作図Rect,color
        """
        collide_flag = False
        all_bomb_arr = []
        for (_, e_bomb) in self.enemy_arr:
            e_bomb.firing(g_count, l_b_rect, self.e_bomb_color)
            bomb_arr = e_bomb.draw()
            all_bomb_arr += bomb_arr
            is_collide = e_bomb.check_collision_to_l_base(l_b_rect, self.e_bomb_color)
            if is_collide:
                collide_flag = True
            #
        return collide_flag, all_bomb_arr

    def check_collision_by_missile(self, missile_rect):
        """ 衝突チェック (全ての敵に対してミサイル) 衝突した敵は消滅する

        Args:
            missile_rect (Rect): ミサイル

        Returns:
            len (int): 生き残っている敵の数
        """
        if missile_rect is not None:
            cnt_before = len(self.enemy_arr)
            for idx, (rect, _) in enumerate(self.enemy_arr):
                is_collide = missile_rect.colliderect(rect)
                if is_collide:
                    del self.enemy_arr[idx]
                    break
            cnt_after = len(self.enemy_arr)
            # 敵が少なくなったら、IntervalとSpeedを再設定
            if cnt_after < cnt_before:
                for (_, e_bomb) in self.enemy_arr:
                    e_bomb.set_interval_speed(cnt_after)
        #
        return len(self.enemy_arr)

    def all_bomb_clear(self):
        """ 全敵の爆弾をクリア
        """
        for (_, e_bomb) in self.enemy_arr:
            e_bomb.all_clear()


class EnemyBombs:
    """ 敵の爆弾 (１つの敵に対する)
    """
    def __init__(self, base_x, base_y):
        # 爆弾のRect
        self.rect = pygame.Rect((base_x, base_y), (E_BOMB_WIDTH, E_BOMB_HEIGHT))
        # 発射間隔
        self.interval = 0
        # スピード
        self.speed = 0
        # 爆弾リスト　（画面内に表示される複数の爆弾）
        self.bomb_arr = []

    def set_interval_speed(self, n_enemy):
        """ Interval, Speed 設定 (設定範囲(randomのmin,max)は敵の数を考慮)

        Args:
            n_enemy (int): 敵の数
        """
        try:
            # 発射間隔
            # 先頭の数値がn_enemy以下で最大
            (_, (r_min, r_max)) = max([(n, v) for (n, v) in E_BOMB_INTERVAL_RANGE if n <= n_enemy], key=lambda x: x[0])
            self.interval = random.randrange(r_min, r_max)
            # スピード
            (_, (r_min, r_max)) = max([(n, v) for (n, v) in E_BOMB_SPEED_RANGE if n <= n_enemy], key=lambda x: x[0])
            self.speed = random.randrange(r_min, r_max)
        except ValueError as e:
            print(f"Interval or Speed 範囲指定エラー {str(e)}")

    def firing(self, g_count, l_b_rect, b_color):
        """ 爆弾発射

        Args:
            g_count (int): ゲームカウント (発射間隔決定用)
            l_b_rect (Rect): 発射台のRect(発射角度計算用)
            b_color (color): 爆弾色
        """
        if g_count % self.interval == 0:
            # 爆弾発射位置と発射台との角度計算
            target_x = l_b_rect.x + l_b_rect.w // 2
            target_y = l_b_rect.y
            bomb_x = self.rect.x + self.rect.w // 2
            bomb_y = self.rect.y + self.rect.h
            angle_red = math.atan2((target_y-bomb_y), (target_x-bomb_x))
            # スピードによる X,Y 方向の移動量を計算
            notch_x = math.cos(angle_red) * self.speed
            notch_y = math.sin(angle_red) * self.speed
            r_rect_x = float(self.rect.x)
            r_rect_y = float(self.rect.y)
            self.bomb_arr.append((self.rect.copy(), (r_rect_x, r_rect_y), (notch_x, notch_y), b_color))

    def draw(self):
        """ 作図

        Returns:
            b_rect_arr (list[tuple(rect, color)]): 爆弾作図 (単一敵の画面内表示爆弾)
                                                    スクリーン外は除外

        """
        b_rect_arr = []
        for idx, (rect, (r_rect_x, r_rect_y), (notch_x, notch_y), b_color) in enumerate(self.bomb_arr):
            r_rect_x += notch_x
            r_rect_y += notch_y
            rect.x = int(r_rect_x)
            rect.y = int(r_rect_y)
            rect = pygame.Rect((rect.x, rect.y), (rect.w, rect.h))
            if (0 < rect.x < SCREEN_WIDTH) and (0 < rect.y < GAME_HEIGHT):
                self.bomb_arr[idx] = (rect, (r_rect_x, r_rect_y), (notch_x, notch_y), b_color)
                b_rect_arr.append((rect, b_color))
            else:
                del self.bomb_arr[idx]
        return b_rect_arr

    def check_collision_to_l_base(self, l_b_rect, b_color):
        """ 発射台との衝突チェック (命中した爆弾は削除)

        Args:
            l_b_rect (rect): 発射台
            b_color (color): 爆弾の色 (この色と爆弾の色が同じ時に衝突とする)

        Returns:
            collide_flg (bool): true: 発射台に命中した爆弾がある
        """
        collide_flg = False
        for idx, (rect, _, _, color) in enumerate(self.bomb_arr):
            if l_b_rect.colliderect(rect):
                del self.bomb_arr[idx]
                if color == b_color:
                    collide_flg = True
        #
        return collide_flg

    def all_clear(self):
        """ 全爆弾の削除
        """
        self.bomb_arr = []


class LaunchBase:
    """ 発射台
    """
    def __init__(self):
        self.rect = pygame.Rect((L_BASE_START_X, L_BASE_START_Y), (L_BASE_WIDTH, L_BASE_HEIGHT))
        self.notch_1_x, self.notch_1_y = L_BASE_NOTCH_1_X, L_BASE_NOTCH_1_Y
        self.notch_2_x, self.notch_2_y = L_BASE_NOTCH_2_X, L_BASE_NOTCH_2_Y
        #
        self.missile_rect = None
        self.missile_fired = False      # ミサイル生存有無 (画面内に表示中は発射できない)

    def move_1(self, keys):
        """移動キー押下時発射台を移動する (上下左右)

        Args:
            keys (event.key):  押下キー
        """
        # print(f"Earth.move_1 {keys=}  {keys.RIGHT=}")
        match keys:
            case keys.RIGHT:
                move_x = min(self.rect.x + self.notch_1_x, SCREEN_WIDTH - L_BASE_WIDTH)
                self.rect.move_ip(move_x - self.rect.x, 0)
            case keys.LEFT:
                move_x = max(self.rect.x - self.notch_1_x, 0)
                self.rect.move_ip(move_x - self.rect.x, 0)
            case keys.UP:       # 上方向：LAUNCHER_SPACE_HEIGHT まで
                move_y = max(self.rect.y - self.notch_1_y, GAME_HEIGHT - LAUNCHER_SPACE_HEIGHT)
                self.rect.move_ip(0, move_y - self.rect.y)
            case keys.DOWN:       # 下方向：GAME_HEIGHT まで
                move_y = min(self.rect.y + self.notch_1_y, GAME_HEIGHT - L_BASE_HEIGHT)
                self.rect.move_ip(0, move_y - self.rect.y)
            case _:
                pass

    def move_2(self, keyboard):
        """移動キーを押し続けている時発射台を移動する (上下左右)

        Args:
            keyboard ():  押下キー
        """
        if keyboard.right:
            move_x = min(self.rect.x + self.notch_2_x, SCREEN_WIDTH - L_BASE_WIDTH)
            self.rect.move_ip(move_x - self.rect.x, 0)
        if keyboard.left:
            move_x = max(self.rect.x - self.notch_2_x, 0)
            self.rect.move_ip(move_x - self.rect.x, 0)
        if keyboard.up:       # 上方向：LAUNCHER_SPACE_HEIGHT まで
            move_y = max(self.rect.y - self.notch_2_y, GAME_HEIGHT - LAUNCHER_SPACE_HEIGHT)
            self.rect.move_ip(0, move_y - self.rect.y)
        if keyboard.down:       # 下方向：GAME_HEIGHT まで
            move_y = min(self.rect.y + self.notch_2_y, GAME_HEIGHT - L_BASE_HEIGHT)
            self.rect.move_ip(0, move_y - self.rect.y)

    def start(self):
        """ スタート位置に設定
        """
        self.rect = pygame.Rect((L_BASE_START_X, L_BASE_START_Y), (L_BASE_WIDTH, L_BASE_HEIGHT))

    def get_rect(self):
        """ 発射台Rect取得

        Returns:
            l_rect (rect); 発射台Rect
        """
        return self.rect

    def missile_firing(self):
        """ ミサイル発射
        """
        if not self.missile_fired:      # 既に発射済みで画面表示中は発射できない
            m_x = self.rect.x + (L_BASE_WIDTH - MISSILE_WIDTH) // 2
            m_y = self.rect.y - L_BASE_HEIGHT
            self.missile_rect = pygame.Rect((m_x, m_y), (MISSILE_WIDTH, MISSILE_HEIGHT))
            self.missile_fired = True

    def missile_move(self):
        """ ミサイル移動
        """
        if self.missile_fired:
            m_y = self.missile_rect.y - MISSILE_SPEED
            if m_y > 0:
                self.missile_rect.move_ip(0, -MISSILE_SPEED)
            else:
                self.missile_fired = False

    def get_missile_rect(self):
        """ ミサイルRect取得

        Returns:
            m_rect (rect); ミサイルRect

        """
        if self.missile_fired:
            return self.missile_rect
        else:
            return None
