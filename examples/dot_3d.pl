# xylem:job xylem:math.dot_3d
# xylem:function dot_3d_pl

sub dot_3d_pl {
    my ($x1, $y1, $z1, $x2, $y2, $z2) = @_;
    return $x1 * $x2 + $y1 * $y2 + $z1 * $z2;
}
