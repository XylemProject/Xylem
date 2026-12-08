# xylem:job xylem:math.min2
# xylem:function min2_pl

sub min2_pl {
    my ($x, $y) = @_;
    return $x <= $y ? $x : $y;
}
