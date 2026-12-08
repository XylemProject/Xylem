# xylem:job xylem:math.max3
# xylem:function max3_pl

sub max3_pl {
    my ($x, $y, $z) = @_;
    my $m = $x >= $y ? $x : $y;
    return $m >= $z ? $m : $z;
}
