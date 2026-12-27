from tokenizer import Tokenizer

VOCAB = {"a": 5, "b": 6, " ": 7}


def test_blank_between_and_around_chars():
    tok = Tokenizer(VOCAB, blank_id=3)
    assert tok.encode("ab ") == [3, 5, 3, 6, 3, 7, 3]


def test_unknown_characters_are_dropped():
    tok = Tokenizer(VOCAB, blank_id=3)
    assert tok.encode("xa1") == [3, 5, 3]


def test_no_speech_when_only_unknown():
    tok = Tokenizer(VOCAB, blank_id=3)
    assert not tok.has_speech(tok.encode("xyz"))
    assert tok.has_speech(tok.encode("a"))


def test_spaces_and_punctuation_alone_are_not_speech():
    tok = Tokenizer({" ": 7, "?": 8, "ক": 9}, blank_id=3)
    assert not tok.has_speech(tok.encode(" ? "))
    assert tok.has_speech(tok.encode("ক"))
