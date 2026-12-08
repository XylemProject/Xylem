# xylem:job xylem:math.dot_2d
# xylem:function dot_2d_pl

sub dot_2d_pl {
    my ($x1, $y1, $x2, $y2) = @_;
    return $x1 * $x2 + $y1 * $y2;
}
