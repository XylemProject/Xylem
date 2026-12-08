# xylem:job xylem:math.length_squared_3d
# xylem:function length_squared_3d_pl

sub length_squared_3d_pl {
    my ($x, $y, $z) = @_;
    return $x * $x + $y * $y + $z * $z;
}
