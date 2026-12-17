"""tools/works/zh_pinyin_restore.py (the review of Dec. 17, 2026, of commit 11c4f641): the readers' pinyin put back where
the machine's replaced it; English in the quote slot left; a slot changed since the commit left."""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(os.path.dirname(os.path.dirname(HERE)), "tools", "works", "zh_pinyin_restore.py")
spec = importlib.util.spec_from_file_location("zh_pinyin_restore", P)
zr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(zr)


def test_the_readers_words_put_back():
    old = ('CCP Fengyang County Committee 中共鳳陽縣委, "Guanyu Xiaoxihe gongshe huairen dangdao" 《關於小溪河公社壞人當道》, '
           'Feb. 1960. Fan Zhizhong 范志中.')
    new = ('CCP Fengyang County Committee 中共鳳陽縣委, "Guanyu xiaoxi He gongshe huairen dang dao" 關於小溪河公社壞人當道, '
           'Feb. 1960. Fan Zhi zhong 范志中.')
    out, done = zr.restore(old, new)
    assert out == ('CCP Fengyang County Committee 中共鳳陽縣委, "Guanyu Xiaoxihe gongshe huairen dangdao" 關於小溪河公社壞人當道, '
                   'Feb. 1960. Fan Zhizhong 范志中.')
    assert len(done) == 2


def test_a_reading_in_quotes_and_english_left():
    old = '"Youcai liangzhong he \'Chuannong changjiao\'" 〈油菜良种和“川农长角”〉; "Gradually Eliminate Carrying" 《逐步消灭背》.'
    new = '"Youcai liangzhong he \'chuan nongzhang jiao\'" 油菜良种和“川农长角”; "Zhubu xiaomie bei" 逐步消灭背.'
    out, _ = zr.restore(old, new)
    assert out == '"Youcai liangzhong he \'Chuannong changjiao\'" 油菜良种和“川农长角”; "Zhubu xiaomie bei" 逐步消灭背.'


def test_a_slot_changed_since_the_commit_is_left_and_a_second_run_changes_nothing():
    old = '"Guanyu Xinyang shijian" 《关于信阳事件》.'
    then = '"Guanyu xinyang shijian" 关于信阳事件.'
    assert zr.restore(old, '"Guanyu Xinyang shijian de yishu" 关于信阳事件.', then)[1] == []
    out, done = zr.restore(old, then + " Made public: [[w.a]] (1998).", then)
    assert out == '"Guanyu Xinyang shijian" 关于信阳事件. Made public: [[w.a]] (1998).'
    assert zr.restore(old, out, then)[1] == []
