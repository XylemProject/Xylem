# xylem:job xylem:math.length_3d
# xylem:function length_3d_pl

sub length_3d_pl {
    my ($x, $y, $z) = @_;
    return sqrt($x * $x + $y * $y + $z * $z);
}
