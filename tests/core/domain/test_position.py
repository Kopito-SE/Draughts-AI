from draughts.core.domain.position import Position

class TestPosition:
    def test_valid_position(self):
        position = Position(3, 4)

        assert position.is_valid() is True

    def test_top_left_position_is_valid(self):
        position = Position(0, 0)

        assert position.is_valid() is True

    def test_bottom_right_position_is_valid(self):
        position = Position(7, 7)

        assert position.is_valid() is True

    def test_negative_row_is_invalid(self):
        position = Position(-1, 3)

        assert position.is_valid() is False

    def test_negative_column_is_invalid(self):
        position = Position(3, -1)

        assert position.is_valid() is False

    def test_row_eight_is_invalid(self):
        position = Position(8, 3)

        assert position.is_valid() is False

    def test_column_eight_is_invalid(self):
        position = Position(3, 8)

        assert position.is_valid() is False

    def test_positions_with_same_coordinates_are_equal(self):
        first = Position(2, 5)
        second = Position(2, 5)

        assert first == second

    def test_position_with_different_coordinates_are_not_equal(self):
        first = Position(2, 5)
        second = Position(2, 6)

        assert first != second

    def test_position_is_immutable(self):
        position = Position(2, 3)

        try:
            position.row = 5
            assert False, "Position should be immutable"

        except AttributeError:
            pass
