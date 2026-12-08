# xylem:job xylem:math.in_range
# xylem:function in_range_pl

sub in_range_pl {
    my ($x, $low, $high) = @_;
    return $low <= $x && $x <= $high;
}
