# xylem:job xylem:math.angle_between_2d
# xylem:function angle_between_2d_pl

sub angle_between_2d_pl {
    my ($x1, $y1, $x2, $y2) = @_;
    return atan2(abs($x1 * $y2 - $y1 * $x2), $x1 * $x2 + $y1 * $y2);
}
