# xylem:job xylem:math.cross_2d
# xylem:function cross_2d_pl

sub cross_2d_pl {
    my ($x1, $y1, $x2, $y2) = @_;
    return $x1 * $y2 - $y1 * $x2;
}
