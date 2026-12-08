# xylem:job xylem:math.chebyshev
# xylem:function chebyshev_pl

sub chebyshev_pl {
    my ($x1, $y1, $x2, $y2) = @_;
    my $p = abs($x2 - $x1);
    my $q = abs($y2 - $y1);
    return $q > $p ? $q : $p;
}
