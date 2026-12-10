"""Exercise Taiwan weekly mission OCR without starting the game client."""
import ast
from pathlib import Path
import re
import unittest


SOURCE = Path(__file__).resolve().parents[1] / 'FGO-py' / 'fgoDetect.py'
tree = ast.parse(SOURCE.read_text(encoding='utf-8'))
detector = next(node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == 'XDetectTW')
method = next(node for node in detector.body if isinstance(node, ast.FunctionDef) and node.name == '_weeklyMissionIncludesMinions')
namespace = {'re': re}
exec(compile(ast.Module(body=[method], type_ignores=[]), str(SOURCE), 'exec'), namespace)
includes_minions = namespace[method.name].__func__


class TaiwanWeeklyMissionTests(unittest.TestCase):
    def test_servant_counter_with_ocr_errors_from_the_game_log(self):
        self.assertFalse(includes_minions('意一種者歌騎戰甲被香奧出的龍人除不'))

    def test_servant_counter_when_the_noun_is_missing(self):
        self.assertFalse(includes_minions('任意一種3騎（戰鬥中被召喚出來的敵人除外）'))

    def test_servants_in_exclusion_do_not_change_an_enemy_objective(self):
        self.assertTrue(includes_minions('任意一種敵人15個（戰鬥中被召喚出來的從者除外）'))

    def test_rider_class_does_not_imply_a_servant_objective(self):
        self.assertTrue(includes_minions('擊敗騎階敵人15個'))
