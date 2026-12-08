# xylem:job xylem:math.diff
# xylem:function diff_pl

sub diff_pl {
    my ($x, $y) = @_;
    return $x >= $y ? $x - $y : $y - $x;
}
