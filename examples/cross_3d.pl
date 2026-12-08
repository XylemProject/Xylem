# xylem:job xylem:math.cross_3d
# xylem:function cross_3d_pl

sub cross_3d_pl {
    my ($x1, $y1, $z1, $x2, $y2, $z2) = @_;
    return ($y1 * $z2 - $z1 * $y2, $z1 * $x2 - $x1 * $z2, $x1 * $y2 - $y1 * $x2);
}
