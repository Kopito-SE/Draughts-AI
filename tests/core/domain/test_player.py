from draughts.core.domain.player import Player

class TestPlayer:
    def test_black_player_exist(self):
        assert Player.BLACK.value == "black"

    def test_white_player_exist(self):
        assert Player.WHITE.value == "white"

    def test_players_are_different(self):
        assert Player.BLACK != Player.WHITE
