# xylem:job xylem:math.length_2d
# xylem:function length_2d_pl

sub length_2d_pl {
    my ($x, $y) = @_;
    return sqrt($x * $x + $y * $y);
}
