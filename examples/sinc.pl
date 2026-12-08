# xylem:job xylem:math.sinc
# xylem:function sinc_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub sinc_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub sinc_pl {
    my ($x) = @_;
    if (!(sinc_pl_isfinite($x))) {
        return undef;
    }
    if ($x == 0) {
        return 1.0;
    }
    return sin($x) / $x;
}
