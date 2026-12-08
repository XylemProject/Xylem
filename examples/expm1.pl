# xylem:job xylem:math.expm1
# xylem:function expm1_pl

# math.expm1: Kahan's accurate exp(x) - 1.
sub expm1_pl_expm1 {
    my $x = shift;
    my $u = exp($x);
    return $x if $u == 1.0;
    my $um1 = $u - 1.0;
    return -1.0 if $um1 == -1.0;
    return $um1 if abs($x) > 1.0;
    return $um1 * $x / log($u);
}

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub expm1_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub expm1_pl {
    my ($x) = @_;
    if (!(expm1_pl_isfinite($x))) {
        return undef;
    }
    return expm1_pl_expm1($x);
}
