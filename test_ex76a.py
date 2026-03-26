__author__ = "Высоцкая И.Д."
'Модуль с тестами'

from func_ex76a import * # подключаем модуль с функциями
import pytest

"""Тесты"""
def test():
    assert color_box(2,2,3,3) == True # по диагонали
    assert color_box(2,1,2,2) == False # соседние
    assert color_box(1,1,8,8) == True # на противоположных углах доски
    assert color_box(7,3,2,6) == True # рандомные поля доски