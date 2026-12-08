# xylem:job xylem:math.min3
# xylem:function min3_pl

sub min3_pl {
    my ($x, $y, $z) = @_;
    my $m = $x <= $y ? $x : $y;
    return $m <= $z ? $m : $z;
}
