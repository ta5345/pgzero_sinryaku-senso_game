""" サブ 処理
"""
import time
from const import COLOR_TXT_INFO_1, COLOR_TXT_INFO_2


def disp_text(game_stage, alive_count, alive_enemy, m_time):
    """  ゲームステージ テキスト 作成

    Args:
        game_stage (int): ゲームステージ 0:開始前 1:ゲーム中 2:結果表示
        alive_count (int): 発射基地生き残りカウンタ
        alive_enemy (int): 敵 数
        m_time (MeasureTime): 時間計測

    Returns:
        mas (str): 表示 テキスト
        color (color): 表示色
    """
    color = COLOR_TXT_INFO_2
    if game_stage == 0:
        msg = f"Press Space bar to start game."
    else:
        if (alive_count > 0) and (alive_enemy > 0):
            game_time = m_time.get_cur_time()
            msg = f"{game_time}  Alive Enemy : {alive_enemy}  Alive : {alive_count}"
            color = COLOR_TXT_INFO_1
        elif alive_count > 0:
            game_time = m_time.get_end_time()
            msg = f"Game Over You Win  {game_time}  Alive : {alive_count}  --> Press Space bar"
        else:
            game_time = m_time.get_end_time()
            msg = f"Game Over You Lost  {game_time}  Alive Enemy : {alive_enemy}  --> Press Space bar"
    #
    return msg, color


class MeasureTime:
    """ 時間計測
    """
    _start_time = None
    _end_time = None

    @classmethod
    def start(cls):
        """ 計測開始
        """
        cls._start_time = time.perf_counter()  # 計測開始
        cls._end_time = cls._start_time

    @classmethod
    def get_cur_time(cls):
        """ 現在の経過時間出力

        Returns:
            cur_time (str): 現在の経過時間
        """
        if cls._start_time is None:
            return "[00:00]"
        cls._end_time = time.perf_counter()  # 計測終了
        return cls.to_txt()

    @classmethod
    def get_end_time(cls):
        """ 最終の経過時間出力

            Returns:
                last_time (str): 最終のの経過時間
            """
        return cls.to_txt()

    @classmethod
    def to_txt(cls):
        """ 経過時間文字表示

        Returns:
            timer (str): 経過時間文字　[mm:ss]
        """
        m_time = int(cls._end_time - cls._start_time)
        timer = f"[{m_time // 60:02}:{m_time % 60:02}]"
        return timer
