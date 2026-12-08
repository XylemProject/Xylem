# xylem:job xylem:math.look_direction_2d
# xylem:function look_direction_2d_pl

sub look_direction_2d_pl {
    my ($from_x, $from_y, $to_x, $to_y) = @_;
    return atan2($to_y - $from_y, $to_x - $from_x);
}
